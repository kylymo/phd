---
name: defense-presentation
description: 'Use when designing, auditing, or compressing a thesis or dissertation defense deck. Treat the talk as a claim machine for a committee that already has the manuscript: map theses to evidence, separate spoken slides from backup, and keep titles as claims.'
version: 1.0.0
author: Derived from comparative dissertation-defense practice
license: MIT
metadata:
  hermes:
    tags: [dissertation, thesis, defense, presentation, academic-talk]
    related_skills: [claims, thesis-review, structure, redteam]
---

# Defense Presentation

## Overview

A dissertation defense is not a tour of the thesis. It is a **claim machine** for a committee that already has the book. The spoken deck must make the theses votable in the allotted time. Everything else is backup or CV.

This skill designs or audits that machine. It does not polish slide typography, invent results, or rewrite the thesis. Combine it with `claims` to compress the scientific story, `thesis-review` to check whether the manuscript actually supports the theses, `structure` for abstract/intro prose, and `redteam` for experimental threats the committee is likely to ask.

## When to Use

Use when the user asks to:

- design a defense, viva, or final-presentation spine from a thesis, outline, or prior decks;
- audit an existing defense deck against argument, not aesthetics;
- split spoken slides from opponent replies and backup;
- turn theses into slide titles, evidence clusters, and Q&A cards.

Do not use as the only pass for grammar, bibliography, or a domain-specific proof audit. Do not treat a conference talk, teaching lecture, or funding pitch as a defense unless the user says the audience is a thesis committee.

## Input handling

Treat supplied files, paths, and prior decks as **read-only** by default. Return the spine, audit, and proposed slide titles in the response. Do not overwrite a `.pptx`, `.pdf`, `.tex`, or Beamer source unless the user explicitly requests an in-place edit and a backup or version-control checkpoint exists.

If prior defenses are attached, extract **genre conventions** (act order, spoken length, opponent-slide habit, what counts as backup). Do not copy domain content, figures, numbers, or named contributions into the user's deck.

If time limit, faculty custom, or number of theses is missing and would change the spine, state the assumption (default: 20–25 minutes, 22–28 spoken slides, theses already numbered in the manuscript) and proceed.

## What the committee is scoring

In order:

1. Is the problem real and scoped?
2. What did the candidate claim? (theses / RQs)
3. What did the candidate actually build or prove?
4. How do we know it works, and under what limits?
5. What is new versus prior work and standards?
6. Do the theses close?

If a spoken slide does not serve one of those six, it is optional or backup.

## Operating rules

1. **Title is the claim.** Prefer "Decisions are stable because they use historical state, not instantaneous load" over "Proposed algorithm — high-level flow". Topic titles are a defect.
2. **One slide, one claim.** Body is a figure or 3–5 bullets. Paragraphs belong in speaker notes.
3. **Tag every method slide with the thesis it serves** (`T1`, `T2`, …). Orphaned middle slides are a lab tour.
4. **Put the number on the slide.** A committee cannot argue with a metric they never saw. If the input has no number, mark the slide `MISSING: result` rather than inventing one.
5. **State the limit next to the result**, not only in Q&A.
6. **Name one construct.** The memorable object (named method, protocol, map, estimator) is the idea slide. "A framework" is not a construct.
7. **Failed naive approach is gold.** If an early experiment ruled a design out, place it *before* the proposal.
8. **Two verification modes, labeled.** Typical split: correctness / deadlock / termination versus quantity / accuracy / capacity / stability. Adapt to the field; do not force Petri nets or user studies that the thesis does not contain.
9. **Cite artifacts on the slide that uses them.** Do not narrate a publication travelogue.
10. **Do not invent.** No new experiments, citations, or contribution claims. If a role is missing, emit a source-safe marker such as `MISSING: author input needed`.

## Spoken spine (default)

Keep the spoken deck shorter than a chapter outline. Target **~22 spoken slides** plus a fat backup, unless local custom is stricter.

| # | Act | Job | Typical slides |
|---|---|---|---|
| 0 | Title | Institution, candidate, supervisors, date. No abstract. | 1 |
| 1 | Agenda | Six lines; same words as later section headers. A contract. | 1 |
| 2 | Motivation → problem | Why anyone cares, then **one research question**. Standards belong here as *constraints*, not as a paper review. | 2–3 |
| 3 | Gap | Related work only as contrast: current X does Y; nobody does Z. End on the gap. | 1–2 |
| 4 | Theses | Numbered, testable, short. Not a paragraph of aims. | 1 |
| 5 | One idea | Named construct + one figure. The slide they will remember. | 1 |
| 6 | Solution overview | 2–4 components. No equations yet. | 1 |
| 7 | Work, in claim order | Clusters of **claim → one figure → result → one-sentence implication**. | 8–12 |
| 8 | Positioning | One comparison table or two columns, plus a "we sit here" sentence. | 1 |
| 9 | Contributions | Artifacts, not adjectives. Four to five bullets. Credit splits ("co-designed" vs "led") once. | 1 |
| 10 | Thesis fulfillment | For each thesis: claim → evidence that closed it → leftover limit in half a line. | 1 |
| 11 | Conclusion | What is now possible; main limit; one future direction. Not a second contributions list. | 1 |
| 12 | Publications | Lead with venue quality and name position if the chair expects it. Long tail → backup. | 0–1 |
| 13 | Thank you | Stop talking. | 1 |

Then, still in the **same file**, not optional polish:

- **Opponent replies:** one question per slide; answer as policy + limit + mitigation.
- **Backup:** full flowcharts, extra tables, extra plots, message/protocol structures, CV (students, every project, workshop papers).
- **What-if cards:** the question they will ask, already typeset.

CV slides (supervised students, every grant, every workshop paper) are backup unless the chair requires them in the spoken path.

Use `skills/defense-presentation/templates/spoken-spine.md` when producing a blank claim-titled skeleton. Adapt rows to the supplied theses; do not fill unknown numbers.

## Work-cluster grammar

Each cluster in act 7 follows:

```text
[T#] Claim (slide title)
figure or 3 bullets
one number
one implication sentence
one limit (half line)
```

Typical order, when the thesis has them:

1. How ground truth / data / corpus was obtained
2. Core method
3. Architecture or decision logic
4. Empirical evaluation
5. Formal, analytical, or qualitative verification

Do not interleave "then I published C2". A publication tag on the slide that uses the result is enough.

Related work in the spoken path is **1–2 gap slides**. A comparison table that does not end in "so we sit here" is homework; park extra comparisons in backup.

## Slide-kill test

For each spoken slide: *If this disappeared, would the committee still be able to vote on the theses?*

If yes, it is backup. If no, it stays — and its title must state the claim.

## Talk through-line

Every 3–4 minutes the speaker should be on one of these sentences:

> The field is constrained.  
> Existing answers fail a specific gap.  
> I claimed T1…Tn.  
> I built one named mechanism.  
> I measured or proved it, with these limits.  
> It sits here versus prior work.  
> Therefore the theses hold.

If a stretch of slides cannot be mapped to one sentence, compress or move it to backup.

## Audit procedure

When auditing an existing deck:

1. Reconstruct the six scoring questions from titles alone. If titles are topics, the argument is not on the slides.
2. List theses. Check every later slide for a `T#` tag or an obvious mapping.
3. Count spoken vs hidden/backup. Flag CV and related-work chapters in the spoken path.
4. For each result slide: number present? limit present? implication present?
5. Check that opponent questions, if provided, already have slides.
6. Emit a keep / move-to-backup / rewrite-title / merge list. Do not restyle.

When designing from a thesis with no deck, first extract 1–3 claims with the same discipline as `claims` (specific propositions, evidence pointers, what is *not* novel), then instantiate the spine.

## Output format

- **Part 1 [Spine]:** act table with proposed claim-titles, thesis tags, spoken vs backup, and assumed time budget.
- **Part 2 [Claim map]:** each thesis → slides that close it → evidence pointer in the input → leftover limit. Mark missing links instead of inventing them.
- **Part 3 [Cuts and moves]:** slides or sections to kill, merge, or send to backup, with the slide-kill test as the reason.
- **Part 4 [Q&A pack]:** likely opponent questions as policy + limit + mitigation, one card each. Prefer questions already in the input (reviews, notes); otherwise label them as hypothesized.
- **Part 5 [Open input]:** every `MISSING:` marker.

Output nothing else unless the user asked for a full skeleton file or an in-place deck edit.

## Pitfalls

- Copying a colleague's domain slides because they "looked like a good defense." Steal act order, not content.
- Building a related-work chapter before the theses are votable.
- Speaker notes leaking onto the slide.
- Inconsistent numbering, leftover "hidden in presentation mode" clutter in backup — they *will* ask you to open it.
- Treating "future work" as a substitute for thesis fulfillment.
- Overwriting the user's deck to "be helpful."

## Verification

The result is complete only when:

- every thesis appears on the theses slide **and** on a fulfillment slide;
- every spoken work slide maps to a thesis tag;
- no spoken slide fails the slide-kill test without an explicit exception (title, agenda, thank-you);
- every result slide either shows a number from the input or is marked `MISSING`;
- opponent/Q&A material is separated from the spoken path;
- no new scientific claims were introduced.
