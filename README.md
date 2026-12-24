# no-ask-left-behind + imposter-client

**Put every ask from your client calls on one list, and keep going until each one is met or waits on a person.**

For analysts and consultants who send decks, reports or results pages to a client and have transcripts of the client
calls. `/no-ask-left-behind` turns the calls into a checklist, one row per ask with the client's exact quote, then loops:
brainstorm, dig, verify, until nothing more can be closed without a person. Each recommendation on the draft must also
say **who acts, what changes, and how we will know**.

On its first client run (before the two skills were joined), the checklist loop took 84 asks from two calls through
five rounds in one evening (17 Nov 2026); met went 38 → 62 → 65 → 67 over four strict re-scores, and the loop stopped
itself. Later rounds took it to 70 the next day; a sixth re-score, after slides were cut a day later, read 69.

[![license](https://img.shields.io/github/license/wan-huiyan/no-ask-left-behind)](LICENSE)
[![last commit](https://img.shields.io/github/last-commit/wan-huiyan/no-ask-left-behind)](https://github.com/wan-huiyan/no-ask-left-behind/commits)
[![Tests](https://github.com/wan-huiyan/no-ask-left-behind/actions/workflows/test.yml/badge.svg)](https://github.com/wan-huiyan/no-ask-left-behind/actions/workflows/test.yml)
[![Claude Code](https://img.shields.io/badge/Claude_Code-skills-orange)](https://claude.com/claude-code)

![One loop, two skills](docs/promo.gif)

## The other half: a rehearsal before the call

`/imposter-client` builds AI clients for the client's own people, lets them read your deck and saves the questions they
expect. After the call those predictions are scored, misses included. The two skills run as one loop, and either one can
start it. The rehearsal finds gaps in the deck; it is not a forecast. In our test its predictions were
[no better than plain Claude's](#with-and-without-the-skill).

### The score sheet, on an invented call

In this example the AI client has three questions saved before the call. After the call they are scored like this:

| Predicted or asked | Verdict |
|---|---|
| P1: Who at each branch has to do what differently on Monday? | specific hit |
| P2: Where does the renewal number come from? | generic hit (any reader would ask it) |
| P3: Can the welcome message be sent without hiring anyone? | miss |
| Are the app people just the ones who were going to renew anyway? | unpredicted |
| Can we see children's memberships on their own? Families renew them together. | unpredicted |

```text
Call 2, renewals deck v2: 1 of 3 specific hits (+1 generic); 0 answered in the deliverable; 1 missed; 2 unpredicted
```

**This example is invented**: the client, both calls, the deck, the predictions and the verdicts. It shows how scoring works, not how
accurate the AI clients are. **No hit rate from real client calls is published here**, so treat a prediction as a
rehearsal question, not a forecast. Both transcripts, the saved predictions and the score sheet are in
[examples/scoring](examples/scoring/README.md); run `python3 examples/scoring/tally.py`.

A stand-in test on public parliamentary hearings is set out in [examples/hearings](examples/hearings/README.md). It
was run on 24 December 2026 and showed no gain from the skill ([result](#with-and-without-the-skill)). It does not
replace a test on real client calls.

## The pain

Two things kept going wrong with client work:

1. **Asks got lost.** The asks were spread across hour-long calls, and "have we covered
   everything?" was answered from memory. Some asks never made it onto any list.
2. **We were the only reviewers, and we already knew the data.** The client's honest reaction (what is this chart
   counting, does it agree with our own figures, what should we do about it) only arrived on the call.

## Install

Claude Code:

```bash
/plugin marketplace add wan-huiyan/no-ask-left-behind
/plugin install no-ask-left-behind@wan-huiyan-no-ask-left-behind
```

Without the plugin system, copy the two skill folders:

```bash
git clone --depth 1 https://github.com/wan-huiyan/no-ask-left-behind.git /tmp/no-ask-left-behind
mkdir -p ~/.claude/skills
cp -R /tmp/no-ask-left-behind/plugins/no-ask-left-behind/skills/no-ask-left-behind ~/.claude/skills/
cp -R /tmp/no-ask-left-behind/plugins/no-ask-left-behind/skills/imposter-client ~/.claude/skills/
```

Other agents (Cursor, Codex): the two `SKILL.md` files are plain Markdown instructions. Ask your agent to follow them.

## Quick start

Start from the asks:

```text
You:    Here are the transcripts of our last two client calls. List every ask, build the AI clients,
        and keep going until the checklist is met.                       ← /no-ask-left-behind
```

Or start from a draft you already have:

```text
You:    Interview the AI clients on this rendered deck.            ← /imposter-client
        (every question the deck cannot answer becomes a checklist row, and the loop carries on)
```

## The loop

| Step | What goes in | What comes out | Detail lives in |
|---|---|---|---|
| **1. List requirements** (once) | call transcripts, call notes, emails | `checklist.md`: one row per ask: the ask in plain words, with the client's exact quote and the call it came from; one AI client profile per client person, from the same sources | both |
| **2. Brainstorm** | the open rows, plus the AI clients' must-fixes from the last interview | one line per item: what would close it in the client's terms, and whether it needs a new analysis or only a page edit | `/no-ask-left-behind` |
| **3. Dig** | the brainstorm lines | the analyses, the next draft, and every figure on it traced to a saved file | `/no-ask-left-behind` |
| **4. Verify, against the list** | the new draft | each new finding redone by another agent without seeing the answer; every row re-scored by an agent that did not build the draft, against what the client will see | `/no-ask-left-behind` |
| **4. Verify, with the interview** | the rendered draft only | each slide scored 1–5 on understanding, trust and happiness, plus what each AI client would ask on the call | `/imposter-client` |
| **5. Back to brainstorm** | unmet rows, must-fixes, new AI client questions | the next round's input; each new question becomes a checklist row (`S01`, …) with the AI client as its source; one default per open question, which the human can overrule | `/no-ask-left-behind` |

**Stop when both hold:**
- the re-score's "closable now" list is None: everything left waits on a person, the client or a date;
- every main slide scores 4 or more on understanding and trust, or 4 interview rounds have run.

Also stop if a round does not reduce the set of slides below 4: its own edits may have created the new low scores.

Say which one stopped it. Happy at the round cap is not the same as passed. Do not stop on a met count.

## Who does what in a round

| Step | Who |
|---|---|
| Brainstorm | you, or the strongest model |
| Dig | strongest model, one per open ask that needs analysis |
| Build the draft | strongest model |
| Number check | cheaper model: trace every figure to a file, recompute every percentage |
| Word sweep | cheaper model: search every page of the edited draft for scope and naming words, and list pages that now contradict each other |
| Blind verify | cheaper model: its own query from source, never the dig's tables |
| Strict re-score | strongest model, **never the builder** |
| AI client interview | one top-tier agent per AI client, given only its profile and the rendered slides |
| Defaults | you |

AI client profiles are built from each person's own dated words; anything else is marked inferred. They live in
`~/.claude/client-personas/`, **never in a repo**.

After each client call, `/imposter-client` checks the AI clients against it: the three questions each one predicted
(saved before the call) are scored against what the real person asked, and the rate of specific hits goes in that
profile's changelog before the profile is refreshed from the call.

## Traps both skills guard against

- **The builder marking its own work.** The re-score is always a different agent.
- **Checks passed, picture wrong.** Text checks cannot read charts or video: a clip showed an old draft's numbers under
  a new heading and every text check passed. Only re-reading every clip against the draft caught it.
- **Fix it, never drop it.** An overnight fix "solved" stale clips: the drop rules removed 14 of 17. Removing content is a ruling
  for the human, never a default.
- **An AI client that has read the repo** understands jargon the client never saw. Give it only the profile and the
  render.
- **"I trust it" is not verification.** Numbers still go through the number check.

## With and without the skill

One part tested so far: can `/imposter-client` predict the next questions better than simply asking? We gave agents a real
public committee hearing and asked for ten questions members would raise at the next one. Then we counted how many were
really asked, leaving out questions anyone could guess. Three runs each, marked blind:

| Hearing | Model | With the skill | Without |
|---|---|---|---|
| Pensions | Opus 5.6 | 6.8 of 10 | 6.5 |
| | Sonnet 5.6 | 6.8 | 6.8 |
| Child poverty in Wales | Opus 5.6 | 4.3 | 4.7 |
| | Sonnet 5.6 | 4.7 | 4.7 |

**No gain.** From one transcript, an agent predicts just as well without the skill. The checklist loop, and scoring a deck
slide by slide, were not tested this way. [Transcripts, answers and scores](proof/with-and-without/).

## Limitations

- AI clients are only as good as their profiles. With one short call behind a profile, expect guesses marked inferred.
- An AI client is not the client. It brings likely reactions forward; it does not replace showing the client.
- It is token-heavy: a checklist round ran 5–6 agents and 55–90 minutes; two AI clients over four rounds is eight
  top-tier agents, or up to 24 if every interview is run three times.
- The joined loop (brainstorm step, AI client questions as checklist rows, one stop rule) is the method as now written;
  the two halves were first run separately. Built and tested on slide decks and results pages for one analytics
  client. Other deliverable types should work, but have not been run.

## Version history

Renamed in 1.2.0: `dig-till-done` is now `no-ask-left-behind`, and `client-stand-ins` is now `imposter-client`
("stand-ins" are now "AI clients"). The old repo address redirects here. If you installed an earlier version,
remove it and install again with the commands above.

- **1.6.1** (2026-12-24): publishes a blind test of question predicting, with and without the skill (no gain), and updates the bundled description checker. The skills themselves are unchanged.
- **1.6.0** (2026-12-23): `no-ask-left-behind` 2.3.0 checks that every recommendation says who acts, what changes and
  how we will know. A worked score sheet on an invented call, with a script that checks its quotes and counts it. The
  README now opens with the prediction check. `imposter-client` is unchanged.
- **1.5.0** (2026-12-23): `no-ask-left-behind` 2.2.0 (used privately since 5 Dec). After each round that edits the draft, a
  search of the whole draft finds pages that now contradict each other, which slide-by-slide checks miss. Rounds are
  compared by a stable slide id, not by page number, and the loop stops if a round does not reduce the slides below 4.
- **1.4.0** (2026-12-23): `imposter-client` 1.5.0. Profiles now start from a list of every call and email, and an agent
  opens the original behind every quote, belief and habit: when 31 past decisions in two client profiles were checked
  this way, 19 needed a correction. Profiles record whose objection it is, the client's own definitions and what they
  already run. A must-fix that rests on a client's belief needs its source opened first. Also included, from `imposter-client` 1.4.0 (used privately since 13 Dec): rules against invented quotes and beliefs, three interviews and the median when a slide
  scores 3 or 4, and a fair way to tell whether a profile change helped. `no-ask-left-behind` is unchanged.
- **1.3.0** (2026-12-08): `imposter-client` 1.3.0 adds a check after each client call. Before the call, save each AI
  client's predicted top three questions; after it, a fresh agent scores them against the raw transcript and the
  specific-hit rate goes in the profile's changelog. A real test of each AI client that costs no evidence. The idea of testing against evidence the
  model has not seen comes from [nuwa-skill](https://github.com/alchaincyf/nuwa-skill).
- **1.2.3** (2026-11-26): new 85-second film, back to the shorter story and its flat, bold-colour look. It now
  matches the skills: the checklist rows are requirements in plain words with the call each came from, the loop has
  the five steps (step 1 on its own, 5 going back to 2), the tally runs to 70 of 84, and the AI clients are built
  from their own calls. The chart and the scores on screen are marked as examples.
- **1.2.2** (2026-11-26): new 145-second film that tells one skill at a time. It shows `/no-ask-left-behind`
  in full (requirements as rows, the loop, a separate checker, the tally, the stop rule), then the turning point
  ("checks passed, picture wrong"), then `/imposter-client`, and ends on the two loops joining as an AI client's
  question becomes a new row. The checklist shows each ask as a requirement in plain words, and the step 1 summary
  says the same ("the ask in plain words, with the client's exact quote").
- **1.2.1** (2026-11-25): new 140-second film. It opens on a pile of client asks and our own question
  ("have we delivered everything the client asked for?"), draws step 1 as a separate entry into the loop with step 5
  going back to step 2, and ends on the real tally, 70 of 84 asks met. The first pain point is now "Asks got lost."
- **1.2.0** (2026-11-25): renamed. `dig-till-done` → `no-ask-left-behind` (it names the goal: every client ask answered)
  and `client-stand-ins` → `imposter-client` (one of a family with `imposter-colleague`); "stand-in" → "AI client"
  throughout. Nothing in the method changed.
- **1.1.1** (2026-11-25): two facts in the traps corrected. The overnight drop rules removed 14 of 17 clips, not
  14 of 16, and the clip that showed an old draft's numbers was caught by re-reading every clip, not by an AI client.
- **1.1.0** (2026-11-25): the two skills become one loop that either can start. `no-ask-left-behind` 2.0.0 adds a
  brainstorm step and puts the AI client interview inside verify; `imposter-client` 1.1.0 turns every question the
  draft cannot answer into a checklist row. One shared stop rule. New 101-second film.
- **1.0.0** (2026-11-24): first public release. `no-ask-left-behind` 1.3.1 and `imposter-client` 1.0.0, both made generic
  from a client project, with every client name and figure removed.

## License

MIT
