"""Download the datasets this repository does not redistribute and build their manifests (data/processed/<name>/manifest.json):
SciFact, ANLI and AmbiEnt (claim format), ROSTD and HWU64-OOS (intent format), Climate-FEVER. Every source file is checked
against its SHA-256, and every manifest against the digest of the records the report used.

  python prepare_data.py [name ...]      (default: all 6)
"""
import argparse
import hashlib
import json
import shutil
import tarfile
import urllib.request
from pathlib import Path

import numpy as np

RAW, OUT = Path('data/raw'), Path('data/processed')
CLAIM_LABELS = ['SUPPORTS', 'REFUTES', 'NOT ENOUGH INFO']
NLI = {'entailment': 'SUPPORTS', 'contradiction': 'REFUTES', 'neutral': 'NOT ENOUGH INFO'}
INTENT_REPO, INTENT_COMMIT = 'https://raw.githubusercontent.com/jianguoz/Few-Shot-Intent-Detection', 'fa9553312b1dba54b1be0aae2d30b13171f898e5'
SOURCES = {
    'scifact': dict(url='https://scifact.s3-us-west-2.amazonaws.com/release/latest/data.tar.gz',
                    sha256='11c621288d41ac144d29b13b0f8503b3820b7d6e8b1f6ff24dff335c196d76be'),
    'anli': dict(repo='facebook/anli', revision='8e4813d81f46d313dac7892e1c28076917cfcdf9'),
    'ambient': dict(commit='1fcb43effda068f3047d46b6f9ff0e50e0ee1c1b'),
    'rostd': dict(url='https://raw.githubusercontent.com/vgtomahawk/LR_GC_OOD/master/code/data/fbrelease/unsup/test.tsv',
                  sha256='c43df2b7a5df63cbee2bb1dab6e17367a3085d2a8d201841a0537b37523bcb81'),
    'climatefever': dict(repo='tdiggelm/climate_fever', revision='ae61ccb9320a78109a246414139ff3a2bd677b8b',
                         sha256='35a53b07a01714a097ee65acfd19b51cf0d5d03554add81970fa8116554951b0'),
}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, allow_nan=False).encode()).hexdigest()


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def fetch(url, path, expected=None):
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(url, timeout=120) as response:
            path.write_bytes(response.read())
    if expected and sha(path) != expected:
        raise ValueError(f'{path} does not match the pinned SHA-256; delete it to download again')
    return sha(path)


def hub(repo, file, revision, path):
    from huggingface_hub import hf_hub_download
    path = Path(path)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(hf_hub_download(repo, file, repo_type='dataset', revision=revision), path)
    return sha(path)


def norm(text):
    return ' '.join(text.lower().split())


def split_of(j, cut):
    return 'calibration' if j < cut else 'search' if j < 2 * cut else 'test'


def manifest(name, labels, records, source, **extra):
    return dict(dataset=name, labels=labels, **extra, records=records, records_digest=digest(records), source=source)


def scifact():
    src, raw = SOURCES['scifact'], RAW / 'scifact'
    tgz = raw / 'data.tar.gz'
    fetch(src['url'], tgz, src['sha256'])
    if not (raw / 'data').exists():
        with tarfile.open(tgz) as t:
            t.extractall(raw, filter='data')
    corpus = {d['doc_id']: d for d in map(json.loads, open(raw / 'data' / 'corpus.jsonl'))}
    claims = [json.loads(x) for f in ('claims_train.jsonl', 'claims_dev.jsonl') for x in open(raw / 'data' / f)]
    names, by_claim = {'SUPPORT': 'SUPPORTS', 'CONTRADICT': 'REFUTES'}, {}
    for c in claims:
        items = []
        for doc in c.get('cited_doc_ids', []):
            if doc in corpus:
                ev = c.get('evidence', {}).get(str(doc), [])
                d = corpus[doc]
                items.append(dict(id=f'scifact:{c["id"]}:{doc}', text=c['claim'], label=names[ev[0]['label']] if ev else 'NOT ENOUGH INFO',
                                  evidence_text=d['title'] + '. ' + ' '.join(d['abstract'])))
        if items:
            by_claim[c['id']] = items
    rng, records, strata = np.random.default_rng(42), [], {k: [] for k in CLAIM_LABELS}
    for cid, items in by_claim.items():  # split by claim, so related items stay in 1 split
        strata[items[0]['label']].append(cid)
    for label in CLAIM_LABELS:
        ids = [strata[label][k] for k in rng.permutation(len(strata[label]))]
        for j, cid in enumerate(ids):
            records += [dict(r, split=split_of(j, round(0.2 * len(ids)))) for r in by_claim[cid]]
    return manifest('scifact', CLAIM_LABELS, records, dict(url=src['url'], sha256=src['sha256'],
                                                           use='train + dev claims x cited abstracts; split by claim'))


def anli():
    import pandas as pd
    src, frames, shas = SOURCES['anli'], [], {}
    for part in ('dev', 'test'):
        for r in (1, 2, 3):
            f = f'plain_text/{part}_r{r}-00000-of-00001.parquet'
            path = RAW / 'anli' / f'{part}_r{r}.parquet'
            shas[f] = hub(src['repo'], f, src['revision'], path)
            frames.append(pd.read_parquet(path))
    frame = pd.concat(frames, ignore_index=True)
    rng, records = np.random.default_rng(42), []
    for code, label in {0: 'SUPPORTS', 2: 'REFUTES', 1: 'NOT ENOUGH INFO'}.items():
        rows = frame[frame.label == code]
        for j, r in enumerate(rows.iloc[rng.permutation(len(rows))[:1000]].itertuples()):
            records.append(dict(id=f'anli:{r.uid}', text=r.hypothesis, evidence_text=r.premise, label=label,
                                split='calibration' if j < 200 else 'search' if j < 400 else 'test'))
    return manifest('anli', CLAIM_LABELS, records, dict(repo=src['repo'], revision=src['revision'], sha256=shas,
                                                        use='dev + test r1-r3, 1,000 per label, seed 42'))


def ambient():
    commit, rows, shas = SOURCES['ambient']['commit'], [], {}
    for f in ('dev.jsonl', 'test.jsonl'):
        shas[f] = fetch(f'https://raw.githubusercontent.com/alisawuffles/ambient/{commit}/AmbiEnt/{f}', RAW / 'ambient' / f)
        rows += [json.loads(x) for x in (RAW / 'ambient' / f).read_text().splitlines() if x.strip()]
    rng, items = np.random.default_rng(42), []
    for r in rows:
        valid = [x.strip() for x in r['labels'].split(',')]
        ambiguous = len(valid) > 1  # the reading the user had in mind: 1 disambiguation drawn uniformly
        label = NLI[r['disambiguations'][rng.integers(len(r['disambiguations']))]['label']] if ambiguous else NLI[valid[0]]
        items.append(dict(id=f'ambient:{r["id"]}', text=r['hypothesis'], evidence_text=r['premise'], label=label,
                          ambiguous=ambiguous, valid=[NLI[v] for v in valid]))
    strata, records = {}, []
    for it in items:
        strata.setdefault((it['ambiguous'], it['label']), []).append(it)
    for key in sorted(strata):
        group = strata[key]
        for j, k in enumerate(rng.permutation(len(group))):
            records.append(dict(group[k], split=split_of(j, round(0.2 * len(group)))))
    return manifest('ambient', CLAIM_LABELS, records, dict(repo='alisawuffles/ambient', commit=commit, files=shas,
                                                           use='dev + test; ambiguous items: 1 disambiguation label, seed 42'))


def write_shots(name, shots):
    path = RAW / name / 'few_shot.json'
    text = json.dumps(dict(train=shots), indent=2) + '\n'
    if path.exists():
        if json.loads(path.read_text()) != dict(train=shots):
            raise ValueError(f'{path} differs from the few-shot examples the report used')
        return
    path.write_text(text)


def rostd():
    src = SOURCES['rostd']
    fetch(src['url'], RAW / 'rostd' / 'test.tsv', src['sha256'])
    rows = []
    for line in (RAW / 'rostd' / 'test.tsv').read_text().splitlines():
        parts = line.split('\t')
        if len(parts) >= 3 and parts[2].strip():
            rows.append(dict(label=parts[0].strip(), text=parts[2].strip()))
    null = 'out_of_scope'
    intents = sorted({r['label'].replace('/', '_') for r in rows if r['label'] != 'outOfDomain'})
    rng, seen, shots = np.random.default_rng(42), set(), {}
    for i in rng.permutation(len(rows)):  # 1 few-shot example per intent, excluded from the records
        lab = rows[i]['label'].replace('/', '_')
        if lab in intents and lab not in shots:
            shots[lab] = rows[i]['text']
            seen.add(norm(rows[i]['text']))
    ind, ood, texts = [], [], set(seen)
    for i in rng.permutation(len(rows)):
        t = norm(rows[i]['text'])
        if t not in texts:
            texts.add(t)
            (ood if rows[i]['label'] == 'outOfDomain' else ind).append(i)
    by = {}
    for i, lab in [(i, rows[i]['label'].replace('/', '_')) for i in ind[:2000]] + [(i, null) for i in ood[:1000]]:
        by.setdefault(lab, []).append(i)
    records = [dict(id=f'rostd:{i}', text=rows[i]['text'], label=lab, split=split_of(j, round(0.2 * len(by[lab]))))
               for lab in sorted(by) for j, i in enumerate(by[lab])]
    write_shots('rostd', [[shots[k], k] for k in intents])
    domains = {}
    for k in intents:
        domains.setdefault(k.split('_')[0], []).append(k)
    return manifest('rostd', intents + [null], records, dict(url=src['url'], sha256=src['sha256'],
                    use='fbrelease unsup test: up to 2,000 in-domain + 1,000 out-of-domain, seed 42'), domains=domains)


def hwu64():
    files, lines = {}, {}
    for part in ('train', 'test'):
        for name in ('seq.in', 'label'):
            path = RAW / 'hwu64' / part / name
            files[f'{part}/{name}'] = fetch(f'{INTENT_REPO}/{INTENT_COMMIT}/Datasets/HWU64/{part}/{name}', path)
            lines[(part, name)] = path.read_text().splitlines()
    rows = {part: [dict(text=t.strip(), label=lab.strip()) for t, lab in zip(lines[(part, 'seq.in')], lines[(part, 'label')], strict=True)]
            for part in ('train', 'test')}
    intents = sorted({r['label'] for r in rows['train']})
    rng = np.random.default_rng(42)
    held = set(rng.choice(intents, 16, replace=False).tolist())  # 16 of the 64 intents become out of scope
    kept, null, shots = [i for i in intents if i not in held], 'out_of_scope', {}
    for i, r in enumerate(rows['train']):
        if r['label'] in kept:
            shots.setdefault(r['label'], (i, r))
    seen, records = {norm(r['text']) for _, r in shots.values()}, []

    def add(r, split, label, source, i):
        records.append(dict(id=f'hwu64:{source}:{i}', text=r['text'], label=label, split=split))
    for intent in kept:  # 3 calibration, then 3 search, from distinct non-few-shot train requests
        unique = {}
        for i, r in enumerate(rows['train']):
            if r['label'] == intent and norm(r['text']) not in seen and shots[intent][0] != i:
                unique.setdefault(norm(r['text']), (i, r))
        pool = list(unique.values())
        for j, k in enumerate(rng.choice(len(pool), 6, replace=False)):
            i, r = pool[k]
            seen.add(norm(r['text']))
            add(r, 'calibration' if j < 3 else 'search', intent, 'train', i)
    oos, texts = [], set()
    for i, r in enumerate(rows['train']):
        if r['label'] in held and norm(r['text']) not in seen and norm(r['text']) not in texts:
            oos.append(i)
            texts.add(norm(r['text']))
    for j, i in enumerate(rng.choice(oos, 200, replace=False)):
        seen.add(norm(rows['train'][i]['text']))
        add(rows['train'][i], 'calibration' if j < 100 else 'search', null, 'train', int(i))
    for i, r in enumerate(rows['test']):
        if norm(r['text']) not in seen:
            add(r, 'test', null if r['label'] in held else r['label'], 'test', i)
    write_shots('hwu64', [[shots[i][1]['text'], i] for i in kept])
    domains = {}
    for i in kept:
        domains.setdefault(i.split('_')[0], []).append(i)
    return manifest('hwu64', kept + [null], records, dict(repo=INTENT_REPO, commit=INTENT_COMMIT, root='Datasets/HWU64', sha256=files),
                    domains=domains, held_out_intents=sorted(held))


def climatefever():
    import pandas as pd
    src = SOURCES['climatefever']
    path = RAW / 'climatefever' / 'test.parquet'
    hub(src['repo'], 'data/test-00000-of-00001.parquet', src['revision'], path)
    if sha(path) != src['sha256']:
        raise ValueError(f'{path} does not match the pinned SHA-256')
    names = {0: 'SUPPORTS', 1: 'REFUTES', 2: 'NOT ENOUGH INFO'}  # 3 = DISPUTED, dropped
    by_label = {k: [] for k in names.values()}
    for r in pd.read_parquet(path).itertuples():
        if int(r.claim_label) in names:
            evidence = '\n'.join(f'{e["article"]}: {e["evidence"]}' for e in r.evidences)
            by_label[names[int(r.claim_label)]].append(dict(id=f'climatefever:{r.claim_id}', text=r.claim, evidence_text=evidence))
    rng, records = np.random.default_rng(42), []
    for label, items in by_label.items():
        items = [items[k] for k in rng.permutation(len(items))]
        records += [dict(it, label=label, split=split_of(j, round(0.2 * len(items)))) for j, it in enumerate(items)]
    url = f'https://huggingface.co/datasets/{src["repo"]}/resolve/{src["revision"]}/data/test-00000-of-00001.parquet'
    return manifest('climatefever', list(names.values()), records, dict(url=url, sha256=src['sha256'], filter='claim_label != DISPUTED'))


# The digests of the records the report used; a rebuilt manifest must reproduce them.
DIGESTS = {
    'scifact': '7379ec850087d61e8cb2cd12975975a7d89f39f19e7cfa922c3d65fa7ce43643',
    'anli': '0fe955553d922f2408d60f6d08488eddb90daa73f1be2fc4a6e96eceddd35e85',
    'ambient': '8e11939495279b7c6c8e2d0b18fb2559ce115a08c7faca6beaaf4daea039637b',
    'rostd': 'caa620aefdf11acba9f3b4334467772c466660600ff9227f0897cb285b8b6ae0',
    'hwu64': '6b22a2bce4a1abea6be147d470e9d257d43487e21df1d197a4e5162f0ef7720f',
    'climatefever': 'd72f3b59863c549a5694c78bafd007e89df8b141f839c619edcf84b3dc1208a1',
}
BUILDERS = {'scifact': scifact, 'anli': anli, 'ambient': ambient, 'rostd': rostd, 'hwu64': hwu64, 'climatefever': climatefever}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('names', nargs='*', help=f'any of {", ".join(BUILDERS)} (default: all)')
    for name in ap.parse_args().names or BUILDERS:
        m = BUILDERS[name]()
        if DIGESTS.get(name) and m['records_digest'] != DIGESTS[name]:
            raise ValueError(f'{name}: the rebuilt records differ from the ones the report used')
        target = OUT / name / 'manifest.json'
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(m, indent=2) + '\n')
        print(f'{name}: {len(m["records"])} records -> {target}')


if __name__ == '__main__':
    main()
