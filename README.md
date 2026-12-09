# HillBench 1

HillBench 1 is a benchmark for government affairs research: how well an AI tool finds what
Congress has done and said on an issue. This repository holds the questions, the facts each
answer was scored against, the scores, the method as it was locked before the run, and the
code that turns the fact file into the published scores.

About the benchmark: https://www.hillgenius.com/hillbench.
Results: https://www.hillgenius.com/hillbench/results.

> Code is MIT-licensed ([LICENSE](LICENSE)); data is CC BY 4.0 ([LICENSE-DATA](LICENSE-DATA)). See [NOTICE.md](NOTICE.md).

HillBench 1 is run by HillGenius, a company that sells a research tool for this work. We
designed, ran and graded it ourselves, and we publish these files so the scores can be checked.

## Scores

Score out of 100, averaged over 27 scored questions. Asked November 25, 2026.

| Tool | Model | Score |
|---|---|---|
| Research Desk | HillGenius | 76 |
| ChatGPT | GPT-6.2 | 47 |
| Claude | Opus 5.5 | 40 |
| Gemini | Neon | 31 |

By question type:

| Type | Questions | Research Desk | ChatGPT | Claude | Gemini |
|---|---|---|---|---|---|
| Bills | 5 | 84 | 54 | 31 | 19 |
| Hearings | 5 | 73 | 49 | 35 | 40 |
| Overview | 6 | 76 | 44 | 32 | 23 |
| Who's working on it | 4 | 73 | 45 | 43 | 32 |
| Meeting prep | 4 | 83 | 60 | 69 | 40 |
| Counts | 3 | 58 | 25 | 42 | 42 |

Research Desk is HillGenius's own research tool. It was asked the same questions on the same
day and graded blind alongside the other three, and its results are in every file here.

## Check the scores

Python 3.9 or later, no packages to install:

    python3 code/hillbench_score.py

It reads [facts.csv](facts.csv), [count_questions.csv](count_questions.csv) and
[questions.csv](questions.csv), prints the scores above, and rewrites
[summary.json](summary.json) and [per_question.csv](per_question.csv).

How a question is scored:

- **Fact questions** (bills, hearings, overview, who's working on it, meeting prep). Every
  confirmed fact any tool found is one row of facts.csv. An important fact counts double. A
  tool's score on the question is the weight of the facts it found divided by the weight of
  all the facts, times 100.
- **Count questions** (which members or committees did the most). Each grader judged whether
  the answer named the right leaders: yes 100, partly 50, no 0. The score is the mean of the
  two graders. The facts.csv rows for these three questions are listed for reference and are
  not used in the score.
- **Headline.** The plain mean of the 27 question scores.

Every file here is listed in [SHA256SUMS](SHA256SUMS): `shasum -a 256 -c SHA256SUMS`.

## Files

| File | What it is |
|---|---|
| [questions.csv](questions.csv) | All 33 questions: id, type, issue, wording, and whether it is scored. Six ask for suggestions (who might cosponsor, which offices to meet) and are not scored. |
| [questions.json](questions.json) | The same questions as locked before any tool was asked. |
| [facts.csv](facts.csv) | 699 confirmed facts across the 27 scored questions. For each: the question, the kind of record, the fact, whether each of two markers called it important, its weight, and whether Research Desk, ChatGPT, Claude and Gemini found it (1 or 0). 153 facts are important (both markers agreed). |
| [count_questions.csv](count_questions.csv) | For the three count questions: each grader's call on whether each tool named the right leaders. |
| [per_question.csv](per_question.csv) | One row per scored question with each tool's score. |
| [summary.json](summary.json) | The headline, by-type and per-question scores. |
| [method/METHOD.md](method/METHOD.md) | The method, locked before the draw. |
| [method/GRADER.md](method/GRADER.md) | The graders' instructions. |
| [method/IMPORTANCE-RULE.md](method/IMPORTANCE-RULE.md) | The rule for which facts are important. It was written after the first grading; the markers who applied it did not see which tool found what. |
| [draw/](draw/) | How the issues were picked: the draw script, its output, and the NIST Randomness Beacon pulse used as the seed. |
| [timestamps/](timestamps/) | Lists of file hashes made at each stage (method, draw, questions, answers, grades), each with an OpenTimestamps proof of when it existed. |
| [code/hillbench_score.py](code/hillbench_score.py) | The scoring code. |

Notes on the files:

- The tools' full answers are not in this repository. Their hashes are in
  timestamps/MANIFEST-answers.sha256, so answers published later can be checked against it.
- The draw script needs the 2026 lobbying disclosure activity lines (141,639 of them), which
  are public at lda.senate.gov and are not copied here.
- method/GRADER.md is the file the graders used. The copy hashed in timestamps/MANIFEST.sha256
  named the date of an earlier rehearsal; that date was corrected to November 25, 2026
  before grading, and nothing else was changed.
- method/METHOD.md and the timestamp lists name files from the run that are not published here.

## Limits

- **It is a small set.** 27 scored questions, so the scores by type of question, with three to six questions each, are less certain than the overall score.
- **One run per question.** Each tool answered each question once. A second run could score differently.
- **The list of facts is not everything.** It comes from what the tested systems and the graders found and confirmed, so a fact nobody found is not on it.
- **Wrong claims are not subtracted.** A wrong claim earns nothing but does not lower the score.
- **The importance rule came late.** The rule for which facts are important was written after the first results were seen. The markers who applied it did not see which tool found what.
- **No human baseline.** We did not measure how a person would score on the same questions.
- **We ran it ourselves.** HillGenius designed, ran and graded the test.

Found an error? https://www.hillgenius.com/contact
