# A worked score sheet (invented)

**Everything here is invented**: the client, the people, both calls, the deck, the predictions and the verdicts. No AI was run to make it. It shows how
`/imposter-client` scores its predictions after a client call. It says nothing about how accurate the predictions are.

| File | What it is | When it is written |
|---|---|---|
| [call-1.md](call-1.md) | The earlier call. The AI client's profile is built from it | before the draft |
| [deck.md](deck.md) | The version of the deliverable the client will see | before call 2 |
| [predictions.md](predictions.md) | The AI client's three questions | saved before call 2 starts |
| [call-2.md](call-2.md) | The later call: what the person really asked | call 2 |
| [score-sheet.json](score-sheet.json) | A verdict for each prediction, and the questions nobody predicted | after call 2 |
| [tally-output.txt](tally-output.txt) | What `python3 tally.py` prints | after scoring |

The verdicts are the ones in the skill ([After the client call](../../plugins/no-ask-left-behind/skills/imposter-client/SKILL.md)):

- **specific hit**: the person asked it in substance.
- **generic hit**: asked, but any reader would have asked it. It does not count in the rate.
- **answered in the deliverable**: never came up, and the deck already answers it. A weak miss.
- **miss**: never came up, and the deck does not answer it.
- **unpredicted**: the person asked something nobody predicted.

In real use a fresh agent scores from the predictions, the raw transcript and the deck, without the profile. Here the
verdicts were written by hand to show the format. `tally.py` only checks that each quote is really on the timestamped
line of `call-2.md`, that the sheet scores every prediction in `predictions.md` and no others, and then counts.
