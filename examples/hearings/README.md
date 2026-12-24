# A public stand-in test: predicting a committee's next questions

**Run on 24 December 2026: no gain from the skill.** [Answers and scores](../../proof/with-and-without/README.md).

Real client calls cannot be published, so this test uses UK parliamentary committee hearings. The task: read one
evidence session, and the list of who gives evidence at the next one, then predict the ten questions the committee
asks there. It is scored against the questions really asked, with and without `/imposter-client`. A prediction counts
only if it makes the same demand. Questions anyone would ask are counted apart.

It is a stand-in, not the real thing. A committee is several people asking in public, not one client who knows your
work, and there is no deck. The result says little about your own calls. **Predictions from real client calls
remain untested.**

| Pair | Read first | Predicted and scored against |
|---|---|---|
| Work and Pensions Committee, pensions adequacy | [11 November 2026](https://committees-api.parliament.uk/api/OralEvidence/18296/Document/Html) | [25 November 2026](https://committees-api.parliament.uk/api/OralEvidence/18375/Document/Html) |
| Welsh Affairs Committee, ending child poverty in Wales | [25 November 2026](https://committees-api.parliament.uk/api/OralEvidence/18359/Document/Html) | [9 December 2026](https://committees-api.parliament.uk/api/OralEvidence/18461/Document/Html) |

The links return the transcript as base64 text in a JSON field. For the test, each committee member's turn is kept
whole and each witness's turn is cut after its first 80 words.

Contains Parliamentary information licensed under the Open Parliament Licence v3.0.
