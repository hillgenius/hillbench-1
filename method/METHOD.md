# HillBench method, second run, locked 2026-11-25 before the draw

Approved by Zack Dareshori on 2026-11-25. This is the method of 2026-11-18 (hillbench-run-2026-11-18/METHOD.md) with the changes
listed under "Changes". The 2026-11-18 run is treated as a rehearsal: the chatbot models it used have since been replaced, and the
exact ChatGPT model was not recorded.

## Tools (all asked the same night)
- Research Desk: production configuration at tg-frontend main b26da0f9d7e912ed7cbf74b49857e451a96f2227, unchanged until every tool has finished.
- ChatGPT: Business account; model picker set to "GPT-6.2", thinking effort Medium; web search on; temporary chat; memory and
  chat-history reference off.
- Claude: Ultra account; Opus 5.5, effort Medium; incognito chat; web search on; connectors off; Research off.
- Gemini: Google Workspace account with Gemini Pro; mode "Deeper analysis - 4 Neon", thinking level as the app sets it (recorded);
  temporary chat; web search on.
- For every chat the model is recorded twice: the picker label, and the model name the page itself reports for the answer where the
  page exposes one. If the page reports a model other than the one named above, that chat is discarded and asked again in a fresh chat.
- If an app shows a usage-limit notice, chats in that app stop until the limit resets, then continue. An answer given under a
  usage-limit notice is discarded and asked again.
- One run per question, same words for every tool, one fresh chat per question. A chat that fails to produce an answer is asked again.
- Closed tools (Statt and others) are not included.

## Draw
- `draw.py` (this folder) is the whole rule. Population: the 141,639 LD-2 activity lines for filing year 2026. One draw picks a line
  at random, then one of the issue phrases that line names; the phrase's issue is the drawn issue.
- Skipped draws (next draw used): no specific issue named; issue named by fewer than 3 clients; whole-field issue (broad flag);
  mixed grouping; issue used to build or tune Research Desk (exclusions.md and both rehearsals, exact name); issue drawn in the
  2026-11-18 run, as a question or a reserve (exact name); issue already drawn.
- Seed: the outputValue of the first NIST Randomness Beacon (v2) pulse with a timestamp at or after 2026-11-25T23:15:00Z (6:15 pm ET).
- 33 issues are questions; the next 12 are reserves, used in order, only under these two rules:
  1. Tuned under another name: each drawn issue is compared with the 188 internal test questions (hillbench-plan/internal-questions-all.json),
     the rehearsal questions and the 2026-11-18 questions. If one of them was about the same subject, the issue is replaced. Logged
     with the matching question.
  2. Meeting prep with no one to draw: if no current member has a record on the issue, the issue is replaced.
- Nothing else replaces a drawn issue. A question is void only if graders find zero valid items across all four tools.

## Questions (33)
Types, counts and wording are exactly those of the 2026-11-18 method (S 6, H 5, B 5, W 4, CO 3, M 4, O 3, C 3), produced by
`build_questions.py`. The cosponsor summaries and the meeting-prep member are produced by the same rules (`m_pool.py`; a fresh writer
that sees only the issue name and the 2026-11-18 instruction).

## Run
- Research Desk and the apps start after the draw. Target: all answers within 48 hours of the draw.
- If an app or a model provider is down, wait until it is back and continue. No retry limit. Delays are stated.
- Research Desk text graded is the run file's `answer` field. App text graded is the answer as displayed, without the sources panel.
- No cost cap. Spend is reported, not gated.

## Grading
Exactly as on 2026-11-18: per question every tool's items are pooled; answers are labelled A to D once, before grading; two graders
(one Claude, one GPT with database and web access) work separately and blind; on-topic, scope, counts, CO/O and corrections rules
unchanged; reported per tool with both graders shown. Events after 2026-11-25 are out of scope.

## Changes from 2026-11-18
1. Chatbot models are named and fixed in advance (above) instead of "the app's default".
2. The model is recorded from the page for every answer; usage-limit notices stop the app's chats.
3. Issues drawn on 2026-11-18 are excluded.
4. No recency section.
5. Research Desk is the production configuration of 2026-11-25.
