---
name: imposter-client
description: |
  Review a client deliverable (slide deck, results page, dashboard, report, email) before the client sees it, by
  interviewing AI clients for the client's own people. Each AI client is built from an evidence profile of one real
  client person: their dated words from call transcripts, call notes and email. The AI client reads only the rendered
  deliverable and scores every slide on understanding, trust and happiness. You fix, re-interview and repeat until
  every main slide scores 4 or more, or 4 rounds are done. Use when someone asks "would the client understand this?",
  "impersonate the client", "interview the client", "run the AI clients", "would they trust this?", or before any deck
  goes out. Runs as one loop with /no-ask-left-behind (either can start): that skill checks we answered what they
  asked; this one checks it lands.
author: "Huiyan Wan, built with Claude (Anthropic)"
version: 1.5.0
date: 2026-12-23
---

# AI clients

## The pain this fixes

We review our own deliverables, and we already know the data, the definitions and what we meant. The client does not.
So the first honest reaction to a deck used to arrive on the call: what is this chart counting, does
it agree with our own figures, what should we do about it. An AI client brings that reaction forward, to a point where
it is still cheap to fix.

## One loop, two skills

`/no-ask-left-behind` and `/imposter-client` are two halves of one loop. Either can start it, and each calls the other at a
fixed step. This section is the same, word for word, in both skills.

1. **List requirements (once).** From the call transcripts and emails, write `checklist.md`: one row per ask: the ask in
   plain words, with the client's exact quote and the call date. From the same sources, write one profile per client person who will read
   the deliverable.
2. **Brainstorm.** For every open row: what analysis or page change would close it, in the client's own terms? The
   input is the unmet rows plus the AI clients' must-fix list from the last interview.
3. **Dig.** Run the analyses, build the next draft, and trace every figure on it to a saved file.
4. **Verify, two ways.**
   - **Against the list:** blind-verify the figures from source, then re-score every row strictly, by an agent that did
     not build the draft.
   - **With the interview:** the AI clients read the rendered draft and score each slide on understanding, trust and
     happiness, and say what they would ask on the call.
5. **Back to brainstorm.** The unmet rows, the AI clients' must-fixes and any new question an AI client asked (added as a
   new row, with the AI client as its source) become the next round's input. Take one default per open question so the
   round can run; the human can overrule each.

**Where you start:**
- With `/no-ask-left-behind`: the interview is part of step 4 in every round once there is a draft to render.
- With `/imposter-client` on a draft that already exists: every AI client question the draft cannot answer becomes a
  checklist row, and the loop carries on from step 2.

**Stop when both hold:** the re-score's "closable now" list is None, and every main slide scores 4 or more on
understanding and trust (or 4 interview rounds have run). Report which. Happy at the round cap is not passed.

This skill holds the detail of the profiles and the interview (below); `/no-ask-left-behind` holds the checklist, the
brainstorm, the dig and the re-score.

## Where profiles live: never in a repo

Profiles describe how named client staff read, what they distrust and what wins them over. That must never be pushed
anywhere the client or anyone else can read it. Client repos are often mirrored to the client, and internal repos get
shared.

- Generic home: `~/.claude/client-personas/<client>/<person>.md`, one file per person, or one file for a pair who
  review together.
- If a workflow writes a profile inside a repo, move it out and delete the repo copy before any commit.

## Step 1: build a profile (once per person, refreshed after each call)

Usually two profiles are enough: **the decision-maker** (can I act on this this month, does each slide stand alone?) and
**the data-minded sceptic** (does it match my own numbers, can I trust the source?).

Sections (one heading each):

1. Who they are, and what they do with our work (forward it to a boss? present it?).
2. What they asked us for, as **dated verbatim quotes**, newest first.
3. How they read results: what they look at first, what makes them stop.
4. What makes them trust or distrust a figure, and what they would check it against. Include **their own definitions**
   (which terms, groups and dates their figures count), so a mismatch with your number can be explained on the slide.
5. Their beliefs about their own process that our results could confirm or contradict, and **what they already do**: the
   campaigns, reminders and sessions they have said they run, dated. A slide that proposes something they already run
   loses them; propose the change to it instead.
6. Tone and vocabulary: the words they use, and the jargon that loses them.
7. **Impersonation brief:** numbered rules for an actor agent playing them. Always include these:
   - their phrases are style, never facts: "as I said before…" or "we always…" only with a dated source;
   - a habit or way of reading stays with the person it was recorded for; never move it to a colleague of theirs;
   - **last step before answering:** re-read every sentence that names a person, gives a number, describes a step in
     their process, or says what they said or believe. Judging a slide by a belief the profile records is the job.
     Saying they hold a view on this slide's specific topic, or quoting them on it, needs the profile to show that
     view on that topic; otherwise it is invented;
   - if section 9 exists: say what their account did in the log's own verbs ("my account created that table"), never
     "I own it" without a dated quote.
8. Known gaps: what we do not know about them.
9. *(Optional, technical client staff only.)* **What their systems show they built**: when a client person works in
   a system your team was given access to for this project (a shared cloud project, a shared repo), and only within
   that access, run the "How to scan cloud and GitHub work" steps and fairness rules in `clone-an-imposter` Step 2.
   That is one log-reader agent, top tier if the logs are large; state it before launching. Record what their
   account created or changed, dated. The AI client then knows which tables, fields and pipelines are theirs, and
   reacts to a slide about them as the builder would.
10. Changelog: one line per refresh, plus the prediction hit rate from each call ("After the client call", below).

Rules:
- Every claim carries a dated quote with its source (transcript timestamp, email date). Anything else is marked
  **(inferred)**.
- Read the raw transcript where you can. An AI meeting summary repeats its own transcription errors, and a figure that
  differs from the slide is usually a mishearing, not the client's mistake.
- **List every call and email of the period, and mark each one read in full, summary only or not read.** Search each
  transcript for the person's speaker label: being invited is not speaking. One profile had missed a call through two
  rounds of reading, and that call named two things the client already runs.
- **Open the original for every quote, belief and habit before the first interview**, and read a few turns before and
  after it. Quotes copied from notes are usually word for word; what goes wrong is the meaning: who had the idea, whose
  view it is, whether the plan happened. When 31 past decisions in two client profiles were checked this way, 19 needed
  a correction.
- **Whose objection is it?** Clients often describe what their boss or colleagues will say, then give their own answer.
  Record it as "says others will object that…", with the answer, never as their own view. An AI client built on the
  wrong version pushes you to fix something the real person does not mind.
- After each new call, first score the AI client's predictions against it ("After the client call", below). Then
  **add** quotes and keep the old ones. Back up the file first (`<file>.bak-YYYY-MM-DD`). When a new quote replaces
  an old one, mark the old line superseded right where it sits ("*Superseded YYYY-MM-DD: on the <date> call they
  said…*"), so an actor that reads the old line first does not repeat it.
- Work behaviour only, and fair: no counts of their activity, no working hours or other surveillance detail, nothing
  said in confidence, nothing about health, family or money.

## Step 2: run an interview round

1. **Render the deliverable** the way the client will see it: screenshots per slide at 1440x900, plus the HTML or PDF.
   An AI client judges pictures, not source files.
2. **One agent per AI client, top tier.** Impersonation is judgement work. State the agent count and tier before
   launching: 2 AI clients × 4 rounds = 8 top-tier agents, or up to 24 if every interview is run three times
   (item 6). State which.
3. **The prompt is the full profile file + the rendered slides, and nothing else.** Tell the agent to stay in
   character, to judge only what is ON the slide, and never to open repo files, probe folders or notes. Ask it to
   answer for each slide:
   - **understand alone (1–5)**, and the exact words it did not understand;
   - **happy to see this result (1–5)**, and why;
   - **trust the figure (1–5)**, and what it would check against its own data;
   - one concrete improvement.

   Then overall: happy? impressed? the three things it would ask on the call.
4. **You, not the AI client, write the fix plan.** Check each wish against the standing rules for the project (data
   limits, wording rules, what the client has already ruled). An AI client's wish never overrides a standing rule or a
   number. Before a must-fix that rests on something the client "believes" or "always says" changes a slide, open the
   profile line behind it and its source.
5. **Rebuild, re-check every number, then re-interview with the SAME prompt.** Changing the prompt between rounds makes
   the scores incomparable.
6. **One interview is one sample.** The same actor can score a slide 3 in one run and 4 in the next. When a slide
   scores 3 or 4 on understanding or trust, or the question is whether a fix worked, run that AI client twice more
   on the same render, three runs in all, and use the median score for each slide. It counts as happy if at least two of
   the three say so, and the call predictions come from the first run. The three runs count as one round; put the extra agents in the count
   before launching. Before launching, check the prompt holds the real profile and slides, not a placeholder such
   as "PENDING" or "__FILL__".

## Step 3: when to stop, and how to report it

Stop when every main slide scores **4 or more on understanding and trust** (where an AI client was run three times,
use the median) and every AI client says it is happy, **or after 4 rounds**.

Report honestly which of the two happened. "Happy at the 4-round cap" is not "passed". List every slide still below 4,
with the AI client's reason. A trust score of 3 that means "I would check it against my own data" usually cannot be
fixed with wording. Say so instead of rewording until it goes away.

If a client call on this deliverable is coming, save each AI client's predicted questions now (next section,
part 1).

## After the client call: check what the AI clients predicted

An interview can only show that an AI client agrees with its own profile. The client call is a test it cannot have
seen: what the real person actually asked. It costs no evidence. The call's words still go into the profile; they
just get compared with the predictions first.

1. **Before the call, save the predictions.** From the last interview round, on the exact version the client will
   see, copy each AI client's "three things it would ask on the call" (Step 2) into
   `~/.claude/client-personas/<client>/predictions/<YYYY-MM-DD>-<person>.md`, with the deliverable's name and version.
   Not in the profile: a later AI client must not read its own old guesses. A prediction saved after the call starts
   is not a test.
2. **After the call, score them before you refresh the profile.** A fresh agent (a cheaper tier is fine) gets only the
   predictions file, the raw call transcript (not the AI summary) and the deliverable version the client saw. Not the
   profile. For each prediction it says:
   - **hit**: the person asked it in substance, meaning their question makes the same demand, not just touches the
     same topic. Quote their line with its timestamp. Mark it **generic** if any reader would have asked it ("where
     is this number from?"). Only the specific hits show the profile works.
   - **answered in the deliverable**: it never came up, and the deliverable already answers it (name the slide or
     section). A weak miss: they may not have asked because the answer was there.
   - **miss**: it never came up and the deliverable does not answer it.

   It also lists every question that person asked that nobody predicted. If the person did not speak on the call,
   there is no score.
3. **Record the hit rate in the profile's changelog**, one line. The hit rate counts specific hits only; report the
   generic ones beside it. For example: `2026-03-14 call, results deck v3: 1 of 3 specific hits (+1 generic);
   1 answered on slide 6; unpredicted: "can we split this by region?"`.
4. **Then refresh the profile from the call** (Step 1). The unpredicted questions matter most: they show what the
   profile is missing.

Read the hit rate across several calls, not one: three predictions a call is a tiny sample. A run of misses means the
profile is stale or built from the wrong sources; refresh it before the next deliverable.

**Did a profile change make the AI client better?** The interview scores cannot tell you, since they only show the
actor agreeing with whichever profile it read. Use the next call instead:

1. Before the call, save predictions from **both** profile versions on the same rendered deliverable. To get the
   old version's predictions, run one extra interview with the backup profile (one more top-tier agent per person;
   count it before launching). Save them as `<date>-<person>-A.md` and `-B.md`, and write which is which to a key
   file outside the predictions folder.
2. After the call, **one** scoring agent scores both files in one run, without the key. Scores from different
   scoring runs are not comparable: the same answers can pass about half under one grader and nearly all under
   another.
3. After each call, add the call's quotes to both versions, so they differ only by the change under test. Keep the
   change if the new version's specific hits beat the old one's, totalled over two or three calls.

Adapted from `clone-an-imposter` Step 6c, point 4.

**When a profile turns out to be wrong**, correct it, then search it for other copies of the old claim (the
impersonation brief is the usual one), and look back at the reviews that used it. Tell the user which must-fixes rested
on the wrong line. If another skill or note also uses this person's profile, keep one file and point
the others at it, so a correction reaches all of them, and keep its section numbers fixed.

## Traps (each one happened)

- **An AI client that has read the repo** "understands" jargon the client never saw. Give it only the profile and the
  render.
- **AI clients ask for more content.** Real clients mostly complain about clarity and about what to do. Weigh "add X"
  against the slide's word budget.
- **"I trust it" is not verification.** Numbers still go through the number check.
- **Text checks cannot see pictures.** An animated clip or chart image showed an old draft's numbers under a new
  heading, and every text check passed. Re-render and look at every image and clip after a fix.
- **Fix it, never drop it.** An overnight fix "solved" stale clips by deleting 14 of 17 of them. A fix that removes the
  thing the AI client liked is a regression, even when the scores hold.
- **The actor invents a quote or a belief:** a real phrase reused about another topic, a habit moved to the wrong
  person, an approval step nobody described. The rules in Step 1, item 7 exist for this.
- **Someone else's objection told as the client's own.** On a call, a client described how colleagues react to a finding
  and answered it. The profile stored the reaction as the client's own, in quotation marks, and it stayed there until
  the transcript was reopened. It is still worth answering on a slide, as something others may say.
- **A right position on the wrong date.** An AI client said a rule was on the client's written list,
  but the client only agreed it two weeks after sending that list. Check the date before you repeat to anyone when a client said something.

## Changelog

- 1.0.0, 2026-11-24: made generic from a single-client version, so the method works on any client. The steps, the
  stop rule and the traps come from that client's interview rounds of 19 and 23 Nov 2026.
- 1.1.0, 2026-11-24: one loop with `/no-ask-left-behind`, either skill can start it. The interview is part of the verify
  step, every question the draft cannot answer becomes a checklist row, and both skills share one stop rule. The
  "One loop, two skills" section is identical in both skills.
- 1.2.0, 2026-11-25: renamed from `client-stand-ins`; "stand-in" is now "AI client". Its partner skill `dig-till-done` is
  now `no-ask-left-behind`. Nothing in the method changed.
- 1.3.0, 2026-12-08: new section "After the client call", a check that costs no evidence. Before a client call, save
  each AI client's predicted top three questions outside the profile; after it, a fresh agent scores them against the
  raw transcript and the deliverable the client saw (specific hit, generic hit, answered in the deliverable, miss, plus
  unpredicted questions), and the specific-hit rate goes in the profile's changelog before the profile is refreshed
  from the call. Adapted from the validation idea in nuwa-skill: test against
  evidence the model has not seen.
- 1.4.0, 2026-12-13: ported from `clone-an-imposter` 0.4.1–0.5.0. Three standing rules in every impersonation brief
  (phrases are style, habits stay with their person, and a last step that re-checks every name, number, process
  step, belief and quote), plus the log's own verbs when section 9 exists. An optional section for technical client
  staff: what their systems show they built, scanned with `clone-an-imposter`'s method and fairness rules within the
  project's access. A fairness rule for profiles; superseded lines marked inline. Three interviews and the median
  when a slide scores 3 or 4; never launch with placeholder text in the prompt. Showing a profile change helps:
  predictions from the old and new profile scored blind, by one agent, against the next calls.
- 1.5.0, 2026-12-23: from checking two client profiles against the original transcripts and emails. Step 1: list every
  call and email, open the original behind every quote, belief and habit, record whose objection it is, and keep the
  client's own definitions and what they already run. Step 2: open the source before a must-fix that rests on a belief changes a slide.
  What to do when a profile turns out to be wrong. Two new traps.
