#!/usr/bin/env python3
"""HillBench draw, 2026-11-25. No network, no model calls.
usage: draw.py <NIST beacon outputValue hex> <outfile.json>

Population: every LD-2 activity line for filing year 2026 held in hillbench-plan/lda/data/texts.jsonl
(141,639 lines; identical texts are stored once with their line count, which is the weight).
One draw = pick a line at random (text chosen with probability proportional to its line count), then pick
one of the issue phrases that line names, uniformly at random. The phrase's issue (lda/final_state.json
grouping) is the drawn issue.
A draw is skipped, and the next draw used, when:
  no_issue      the line names no specific issue
  under3        the issue is named by fewer than 3 clients (it is not in the grouped list)
  broad         the issue is a whole field ("health care"), flagged broad in the list
  mixed         the list flags the grouping as mixing unrelated things
  tuned         the issue is named in exclusions.md, was a rehearsal issue, or was drawn (question or reserve)
                in the 2026-11-18 run (exact name)
  repeat        the issue was already drawn
The first 33 accepted issues are the questions, in order; the next 12 are reserves, used in order only for
the two replacement rules in METHOD.md. A seeded shuffle assigns the 33 question types to the 33 slots.
Seed: int(sha512(beacon outputValue hex bytes)) -> random.Random."""
import json, random, re, os, sys, glob, hashlib, bisect, itertools
B = os.path.expanduser('~/.local/share/hillgenius/benchmarks/messaging2')
L = B + '/hillbench-plan/lda'
beacon, outp = sys.argv[1].strip().upper(), sys.argv[2]
rng = random.Random(int(hashlib.sha512(beacon.encode()).hexdigest(), 16))
def key(p): return re.sub(r"\s+", " ", p).strip().strip(" .;,:\"'").lower()
def norm(s): return re.sub(r'\s+', ' ', s.strip().lower())
texts = sorted((json.loads(l) for l in open(L + '/data/texts.jsonl')), key=lambda t: t['tid'])
w = [sum(t['periods'].values()) for t in texts]
cum = list(itertools.accumulate(w)); total = cum[-1]
phr = {}
for fp in sorted(glob.glob(L + '/data/extract/*.jsonl')):
    for l in open(fp):
        if l.strip():
            r = json.loads(l); phr[r['tid']] = r.get('p') or []
issues = json.load(open(L + '/final_state.json'))['issues']
by_key = {}
for i in issues:
    for p in i['_phrases']: by_key[key(p)] = i
named = set()
for line in open(B + '/hillbench-plan/exclusions.md'):
    if line.startswith('|'):
        c = line.strip('|').split('|')[0].strip()
        if c and not set(c) <= set('-: ') and c.lower() != 'issue': named.add(norm(c))
for q in json.load(open(B + '/hillbench-rehearsal/questions.json'))['questions']: named.add(norm(q['issue']))
d2 = json.load(open(B + '/hillbench-rehearsal-2/draw.json'))
for k in ('middle', 'middle_reserves', 'niche', 'niche_reserves'):
    for i in d2[k]: named.add(norm(i['issue']))
d3 = json.load(open(B + '/hillbench-run-2026-11-18/draw.json'))  # first run: every accepted issue, incl. reserves
for i in d3['questions'] + d3['reserves']: named.add(norm(i['issue']))
TYPES = ['S'] * 6 + ['H'] * 5 + ['B'] * 5 + ['W'] * 4 + ['CO'] * 3 + ['M'] * 4 + ['O'] * 3 + ['C'] * 3
NEED = len(TYPES) + 12
acc, log, seen = [], [], set()
while len(acc) < NEED:
    t = texts[bisect.bisect_right(cum, rng.randrange(total))]
    ps = sorted(set(key(p) for p in phr.get(t['tid'], []) if key(p)))
    e = {'n': len(log) + 1, 'tid': t['tid'], 'lines': sum(t['periods'].values())}
    if not ps: e['result'] = 'no_issue'; log.append(e); continue
    p = rng.choice(ps); e['phrase'] = p
    i = by_key.get(p)
    if not i: e['result'] = 'under3'; log.append(e); continue
    e['issue'] = i['issue']; e['clients'] = i['clients']
    if i['broad']: e['result'] = 'broad'
    elif i['mixed']: e['result'] = 'mixed'
    elif norm(i['issue']) in named: e['result'] = 'tuned'
    elif i['issue'] in seen: e['result'] = 'repeat'
    else:
        e['result'] = 'accepted'; seen.add(i['issue'])
        acc.append({'issue': i['issue'], 'clients': i['clients'], 'filings': i['filings'], 'drawn_phrase': p,
                    'example_phrases': i['example_phrases'], 'general_issue_codes': i['general_issue_codes'][:3], 'draw_n': e['n']})
    log.append(e)
types = TYPES[:]; rng.shuffle(types)
counts_kinds = ['committee_hearings', 'x_posts', 'floor_speeches']; rng.shuffle(counts_kinds)
co_dirs = [rng.choice(['A', 'B']) for _ in range(3)]
member_seed = rng.getrandbits(64)
ci = iter(counts_kinds); di = iter(co_dirs)
qs = []
for k, (a, ty) in enumerate(zip(acc[:len(TYPES)], types)):
    q = dict(slot=k + 1, type=ty, **a)
    if ty == 'C': q['counts_kind'] = next(ci)
    if ty == 'CO': q['co_direction'] = next(di)
    qs.append(q)
tally = {}
for e in log: tally[e['result']] = tally.get(e['result'], 0) + 1
out = {'beacon_outputValue': beacon, 'population_lines': total, 'unique_texts': len(texts), 'draws_made': len(log), 'tally': tally,
       'questions': qs, 'reserves': acc[len(TYPES):], 'member_seed': member_seed, 'log': log}
json.dump(out, open(outp, 'w'), indent=1)
print('lines', total, 'draws', len(log), tally)
band = lambda c: '50+' if c >= 50 else ('10-49' if c >= 10 else '3-9')
bt = {}
for q in qs: bt[band(q['clients'])] = bt.get(band(q['clients']), 0) + 1
print('by size', bt)
for q in qs: print(f"{q['slot']:>2} {q['type']:<2} {q['clients']:>4}  {q['issue']}" + (f"  [{q.get('counts_kind') or q.get('co_direction')}]" if q['type'] in ('C', 'CO') else ''))
print('reserves:', '; '.join(a['issue'] for a in acc[len(TYPES):]))
