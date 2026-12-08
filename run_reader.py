"""Run 1 reader LLM on 1 dataset and write its outputs in the format main.py reads (GPU, local vLLM only).

  python run_reader.py --download --reader gemma3                    fetch the pinned checkpoint once
  CUDA_VISIBLE_DEVICES=0 python run_reader.py --reader gemma3 --dataset clinc150
  python run_reader.py --reader nemotron --dataset fever --no-think  the reasoning reader with thinking off

`--dataset` is a dataset name, or clinc150_dev, fever_dev, pubmedqa_dev for the development items. Output:
outputs/readers/<reader>/<dataset>.npz (+ a JSON file with every try). 1 model per GPU; Llama 3.3 70B needs both.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import yaml

from aaa.data import READERS
from aaa.reader import load_model, read


def manifest_path(dataset):
    name, dev = dataset.removesuffix('_dev'), dataset.endswith('_dev')
    if name in ('clinc150', 'fever'):  # development items, then a fresh set excluding them
        return Path(f'data/processed/{name}/{"confirm" if dev else "confirm2"}_manifest.json')
    return Path(f'data/processed/{name}/manifest.json')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--reader', required=True)
    ap.add_argument('--dataset')
    ap.add_argument('--download', action='store_true')
    ap.add_argument('--no-think', action='store_true', help='reasoning reader only: thinking off')
    ap.add_argument('--limit', type=int, help='first N inputs only, written under outputs/readers/smoke/')
    ap.add_argument('--config', type=Path, default=Path('configs/readers.yaml'))
    args = ap.parse_args()
    cfg = yaml.safe_load(args.config.read_text())
    spec = cfg['readers'][args.reader]
    if args.download:
        from huggingface_hub import snapshot_download
        print(snapshot_download(spec['checkpoint'], revision=spec['revision']))
        return
    manifest = json.loads(manifest_path(args.dataset).read_text())
    manifest['dataset'] = args.dataset.removesuffix('_dev')
    if args.limit:
        manifest['records'] = manifest['records'][:args.limit]
    reasoning = args.reader == 'nemotron'
    name = args.dataset + ('_nothink' if args.no_think else '')
    out = (READERS / 'smoke' if args.limit else READERS) / args.reader / f'{name}.npz'
    if out.exists():
        raise FileExistsError(f'{out} exists; reader outputs are written once')
    serving = dict(cfg['serving'], max_model_len=max(cfg['serving']['max_model_len'], 8192) if reasoning else cfg['serving']['max_model_len'])
    llm = load_model(spec, serving, cfg['sampling']['seed'])
    r = read(llm, manifest, cfg['sampling'], reasoning=reasoning, think=not args.no_think, per_input=spec.get('per_input', False))
    recs = manifest['records']
    out.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(out, ids=np.array([x['id'] for x in recs]), y=np.array([manifest['labels'].index(x['label']) for x in recs]),
                        split=np.array([x['split'] for x in recs]), pool=r['pool'], odds=r['odds'], labels=np.array(manifest['labels']))
    out.with_suffix('.json').write_text(json.dumps(dict(ids=[x['id'] for x in recs], tries=r['tries'], redrawn=r['redrawn'])))
    print(f'{args.reader} {name}: {len(recs)} inputs, {len(r["redrawn"])} redrawn -> {out}')


if __name__ == '__main__':
    main()
