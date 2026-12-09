"""HillBench 1 score, from the files in this repository. Python 3.9+, standard library only.

Fact questions: weighted facts found / weighted facts available, as a 0-100 score per question
(an important fact has weight 2, any other fact weight 1; a fact is important when both markers said so).
Count questions: scored on naming the right leaders (yes 100, partly 50, no 0), mean of the two graders.
Headline: the plain mean of the per-question scores.

    python3 code/hillbench_score.py        # prints the scores, writes summary.json and per_question.csv
"""
import collections, csv, json, os, statistics as S
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = ['research_desk', 'chatgpt', 'claude', 'gemini']
rd = lambda name: list(csv.DictReader(open(os.path.join(R, name), newline='')))
qs = {q['id']: q for q in rd('questions.csv')}
byq = collections.defaultdict(list)
for r in rd('facts.csv'): byq[r['question_id']].append(r)
score = {}
for q, facts in byq.items():
    total = sum(int(r['weight']) for r in facts)
    score[q] = {t: 100 * sum(int(r['weight']) * int(r[t]) for r in facts) / total for t in T}
counts = collections.defaultdict(lambda: collections.defaultdict(list))
for r in rd('count_questions.csv'): counts[r['question_id']][r['tool']].append(int(r['points']))
for q, tools in counts.items(): score[q] = {t: S.mean(tools[t]) for t in T}
types = collections.defaultdict(list)
for q in score: types[qs[q]['type_name']].append(q)
out = {
    'edition': 'HillBench 1', 'questions_scored': len(score),
    'overall': {t: round(S.mean(s[t] for s in score.values()), 1) for t in T},
    'by_type': {n: {'questions': len(v), **{t: round(S.mean(score[q][t] for q in v), 1) for t in T}} for n, v in sorted(types.items())},
    'per_question': {q: {t: round(s[t], 1) for t in T} for q, s in sorted(score.items())},
}
json.dump(out, open(os.path.join(R, 'summary.json'), 'w'), indent=1)
with open(os.path.join(R, 'per_question.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['id', 'type_name', 'issue', 'question', 'facts', 'important_facts', *T])
    for q, s in sorted(score.items()):
        w.writerow([q, qs[q]['type_name'], qs[q]['issue'], qs[q]['question'], len(byq[q]),
                    sum(int(r['important']) for r in byq[q]), *[round(s[t], 1) for t in T]])
print(out['overall']); [print(f'  {n}: {v}') for n, v in out['by_type'].items()]
