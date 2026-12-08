"""The reader (report Section 4.4 and Appendix A): 8 sampled answers with a stated confidence and 1 P(True) query per
input, run locally with vLLM."""
import json
import math
import re
from pathlib import Path

import numpy as np

from aaa.posterior import opinion_pool, p_true_log_odds

NONE_OF_THESE = 'none of these'
INTENT = ('clinc150', 'banking77', 'hwu64', 'rostd')  # menu datasets: intents with readable names and "none of these"
REASON_TAIL = '\nThink it through, then end your reply with only the JSON object {"label": ..., "confidence": ...}.'
NOTHINK_TAIL = '\nEnd your reply with only the JSON object {"label": ..., "confidence": ...}.'


def display_labels(labels, dataset):
    if dataset not in INTENT:
        return list(labels)
    names = [label.replace('_', ' ') for label in labels[:-1]] + [NONE_OF_THESE]
    if len(set(names)) != len(names):
        raise ValueError('readable label names must stay unique')
    return names


def few_shot_examples(dataset):
    """1 training request per intent (the first in its official train split), shown next to the intent's name."""
    path = {'clinc150': 'data/raw/clinc150/few_shot.json', 'banking77': 'data/raw/banking77_oos/few_shot.json',
            'hwu64': 'data/raw/hwu64/few_shot.json',
            'rostd': 'data/raw/rostd/few_shot.json'}.get(dataset)
    if path is None:
        return None
    examples = {}
    for text, label in json.loads(Path(path).read_text())['train']:
        examples.setdefault(label, text)
    return examples


def reader_prompt(row, labels, dataset, domains=None, examples=None):
    if dataset in INTENT:
        names = dict(zip(labels, display_labels(labels, dataset)))
        shown = {label: f'{names[label]} (e.g. "{examples[label]}")' if examples and label in examples else names[label]
                 for label in labels}
        groups = domains or {'intents': labels[:-1]}
        listing = '\n'.join(f'{domain.replace("_", " ")}: ' + ', '.join(shown[label] for label in intents)
                            for domain, intents in groups.items())
        return ('Classify this assistant request by intent. Intents by domain:\n' + listing +
                f'\nIf no intent fits, answer "{NONE_OF_THESE}".' + '\nRequest: ' + row['text'])
    if dataset == 'pubmedqa':
        return ('Answer the biomedical research question using only the abstract. Use maybe if the abstract does not '
                'settle the question.\nAllowed labels: ' + json.dumps(labels) + '\nQuestion: ' + row['text'] +
                '\nAbstract: ' + row['evidence_text'])
    return ('Judge the claim using only the supplied evidence. Use NOT ENOUGH INFO if the evidence neither supports nor '
            'refutes the claim.\nAllowed labels: ' + json.dumps(labels) + '\nClaim: ' + row['text'] +
            '\nEvidence: ' + row['evidence_text'])


def verbal_instruction(names):
    return ('\nReturn the most likely label and your confidence from 0 to 100 that this label is the correct answer, '
            f'in JSON. This includes "{names[-1]}": if you answer "{names[-1]}", give your confidence that '
            f'"{names[-1]}" is correct.')


def p_true_prompt(prompt, answer):
    return prompt + f'\nProposed answer: {answer}\nIs the proposed answer correct? Answer True or False.'


def parse_try(text, names, reasoning, need_think=True):
    """1 try -> (label index, confidence in [0, 1]) or None (truncated, no JSON, or a label outside the set)."""
    if reasoning:
        if '</think>' not in text and need_think:
            return None
        found = re.findall(r'\{[^{}]*\}', text.split('</think>')[-1])
        if not found:
            return None
        text = found[-1]
    try:
        obj = json.loads(text)
        label, conf = str(obj['label']).strip(), float(obj['confidence'])
    except (ValueError, KeyError, TypeError):
        return None
    lower = [n.lower() for n in names]
    if label.lower() not in lower or not 0 <= conf <= 100:
        return None
    return lower.index(label.lower()), conf / 100


def load_model(spec, serving, seed):
    """A local vLLM engine for 1 pinned checkpoint (downloaded beforehand; never a hosted API)."""
    from huggingface_hub import snapshot_download
    from vllm import LLM
    path = snapshot_download(spec['checkpoint'], revision=spec['revision'], local_files_only=True)
    overrides = None
    if spec.get('quant_config_drop'):
        drop = set(spec['quant_config_drop'])

        def clean(x):
            if not isinstance(x, dict):
                return x
            assert all(x[k] is None for k in drop & set(x)), 'only null keys may be dropped'
            return {k: clean(v) for k, v in x.items() if k not in drop}
        overrides = {'quantization_config': clean(json.loads(Path(f'{path}/config.json').read_text())['quantization_config'])}
    extra = {k: spec[k] for k in ('tokenizer_mode', 'config_format', 'load_format', 'limit_mm_per_prompt') if spec.get(k)}
    llm = LLM(model=path, tokenizer=path, hf_overrides=overrides, dtype=serving['dtype'], max_model_len=serving['max_model_len'],
              gpu_memory_utilization=serving['gpu_memory_utilization'], max_num_seqs=spec.get('max_num_seqs', serving['max_num_seqs']),
              tensor_parallel_size=spec.get('tensor_parallel', 1), enforce_eager=serving['enforce_eager'], seed=seed,
              quantization='fp8' if spec.get('online_quantization') else None,
              trust_remote_code=spec.get('trust_remote_code', False), **extra)
    llm.template_kwargs = {'date_string': serving['chat_template_date'], **spec.get('chat_template_kwargs', {})}
    return llm


def read(llm, manifest, sampling, reasoning=False, think=True, budget=4096, per_input=False):
    """8 tries per input (seed + 4 x index), a redraw as 8 single samples when no try is valid, the pooled answer and
    its P(True). `reasoning`: free text ending in JSON, with thinking on or off (the reasoning reader). `per_input`: 1
    input per vLLM call, as the main readers were run (GPU results depend on the batch, so this reproduces them)."""
    from vllm import SamplingParams
    from vllm.sampling_params import StructuredOutputsParams
    labels, dataset = manifest['labels'], manifest['dataset']
    names, seed, n = display_labels(labels, dataset), sampling['seed'], sampling['samples']
    schema = {'type': 'object', 'properties': {'label': {'type': 'string', 'enum': names},
              'confidence': {'type': 'integer', 'minimum': 0, 'maximum': 100}},
              'required': ['label', 'confidence'], 'additionalProperties': False}
    base = [reader_prompt(r, labels, dataset, manifest.get('domains'), few_shot_examples(dataset)) for r in manifest['records']]
    system = [{'role': 'system', 'content': '/think' if think else '/no_think'}] if reasoning else []
    tail = (REASON_TAIL if think else NOTHINK_TAIL) if reasoning else ''
    convs = [system + [{'role': 'user', 'content': b + verbal_instruction(names) + tail}] for b in base]
    structured = None if reasoning else StructuredOutputsParams(json=schema)
    max_tokens = budget if reasoning else sampling['max_tokens']
    params = [SamplingParams(n=n, temperature=sampling['temperature'], seed=seed + 4 * i, max_tokens=max_tokens,
                             structured_outputs=structured) for i in range(len(convs))]

    def chat(c, p):
        if not per_input:
            return llm.chat(c, sampling_params=p, use_tqdm=True, chat_template_kwargs=llm.template_kwargs)
        p = p if isinstance(p, list) else [p] * len(c)
        return [llm.chat([x], sampling_params=y, use_tqdm=False, chat_template_kwargs=llm.template_kwargs)[0] for x, y in zip(c, p)]

    def parsed(outputs):
        return [list(t) for t in (parse_try(o.text, names, reasoning, think) if reasoning or o.finish_reason == 'stop' else None
                                  for o in outputs) if t is not None]
    tries = [parsed(out.outputs) for out in chat(convs, params)]
    redraw = [i for i, t in enumerate(tries) if not t]
    if redraw:
        again = chat([convs[i] for i in redraw for _ in range(n)],
                     [SamplingParams(n=1, temperature=sampling['temperature'], seed=seed + 4 * i + 100000 + j, max_tokens=max_tokens,
                                     structured_outputs=structured) for i in redraw for j in range(n)])
        for k, i in enumerate(redraw):
            tries[i] = parsed([o.outputs[0] for o in again[k * n:(k + 1) * n]])
    k = len(labels)
    pool = opinion_pool(tries, k, sampling['smoothing'])
    pool[[not t for t in tries]] = 1 / k  # an input with no valid try casts no vote
    system = [{'role': 'system', 'content': '/no_think'}] if reasoning else []
    convs = [system + [{'role': 'user', 'content': p_true_prompt(b, names[a])}] for b, a in zip(base, pool.argmax(axis=1))]
    lt, lf = [], []
    for out in chat(convs, SamplingParams(max_tokens=1, temperature=0.0, logprobs=20, seed=seed)):
        mass = {'true': 0.0, 'false': 0.0}
        for lp in out.outputs[0].logprobs[0].values():
            word = (lp.decoded_token or '').strip().lower()
            if word in mass:  # "True", " true" etc. are separate tokens; pool them
                mass[word] += math.exp(lp.logprob)
        lt.append(math.log(mass['true']) if mass['true'] > 0 else np.nan)
        lf.append(math.log(mass['false']) if mass['false'] > 0 else np.nan)
    return dict(tries=tries, pool=pool, odds=p_true_log_odds(lt, lf), redrawn=redraw)
