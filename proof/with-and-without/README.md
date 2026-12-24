# With and without the skill

| Test | Model | With the skill | Without | Out of |
|---|---|---|---|---|
| [hearing-1](hearing-1/) | Sonnet 5.6 | 6.8 | 6.8 | 10 |
| [hearing-1](hearing-1/) | Opus 5.6 | 6.8 | 6.5 | 10 |
| [hearing-2](hearing-2/) | Sonnet 5.6 | 4.7 | 4.7 | 10 |
| [hearing-2](hearing-2/) | Opus 5.6 | 4.3 | 4.7 | 10 |

Each score is the average of three runs, each marked by two markers. With three runs a side, a gap under a point can be chance.

## How it was run

- 24 December 2026, in Claude Code subagents that do not load the author's own settings.
- Both sides got the same task and files. The only difference: one side was first told to read `imposter-client/SKILL.md` as of commit `864c3fb`, as "a guide for this kind of work, use what helps".
- The scoring sheet was written before any run. It was written by an agent that had read the skill, so it may favour what the skill looks for.
- Two Opus 5.6 agents marked the answers without being told which side wrote them. They got the answers in opposite orders.
- Every run is published here, whichever way it went. An earlier round on a smaller model is left out, because it is no longer the kind of model people use for this.
- The hearings are real and public: two House of Commons committee sessions in November and December 2026. The task was to read one session and predict what members would ask at the next. The key is what they did ask.
- Contains Parliamentary information licensed under the Open Parliament Licence v3.0.
- This tests one part of the method, predicting questions. It does not test the checklist, or scoring a deck.

## What is in each folder

- `task/`: what both sides were given
- `scoring-sheet.md`: the sheet the markers used
- `answers/`: all answers, named by model, side and run
- `marks.csv`: every score from both markers
