---
name: defense-presentation
description: 'Use when designing, auditing, or compressing a dissertation defence deck. Treat the talk as a claim machine for a committee that has the book: map theses to evidence, separate spoken from backup, use academic section titles not slogans.'
version: 1.1.0
author: Derived from FIIT STU defences (Janeba, Lehoczky, Valaštín)
license: MIT
metadata:
  hermes:
    tags: [dissertation, thesis, defense, presentation, academic-talk, slidev]
    related_skills: [claims, thesis-review, structure, redteam]
---

# Defense Presentation

A dissertation defence is not a tour of the thesis and not a product talk. It is a **claim machine** for a committee that already has the book. The spoken deck must make the theses votable in the allotted time.

This skill designs or audits that machine. It does not invent results, rewrite the thesis, or restyle typography unless asked. Combine with `claims` for the scientific story, `thesis-review` for manuscript support, `structure` for prose, `redteam` for experimental threats.

Viktor Valaštín’s decks live as Slidev markdown in `kylymo/prezka`. The same faculty template applies to other FIIT defences.

## When to Use

- Design a defence / viva spine from a thesis, outline, or prior decks
- Audit an existing deck against argument, not aesthetics
- Restyle a draft that reads marketing / slogan / “six acts”
- Split spoken slides from opponent replies and backup
- Build a Q&A pack from a review letter and/or floor questions

Do not use as the only pass for grammar or bibliography. Do not treat a conference talk, lecture, or grant pitch as a defence unless the audience is a thesis committee.

## Register (FIIT, user-corrected)

**Janeba academic, not claim-slogans.** Section headers, not punch lines.

Use: Motivation · Related work · Research questions · Proposed model and architecture · Evaluation · Contributions · Conclusion · Publications

Rejected by the candidate: titles such as “The ledger can settle. It cannot interpret.”, “Six acts, then questions”, “Feasibility, not superiority” as a heading. The **argument** is still a claim machine; the **visible titles** are faculty section names plus `RQ#` / `T#` tags.

Spoken argument the candidate named, still valid as **RQ1/RQ2**:

1. Thesis problem
2. Existing solutions
3. Double down on architecture (diagrams)

A FIIT defence still needs a **fourth beat: evaluation + fulfilment**. Cutting to only problem / SoTA / architecture looks like a design talk. Janeba and Lehoczky both spent a large block on how we know it works.

## What the committee is scoring

1. Is the problem real and scoped?
2. What did the candidate claim? (theses / RQs)
3. What did the candidate actually build or prove?
4. How do we know it works, and under what limits?
5. What is new versus prior work?
6. Do the theses close?

No seventh act. If a spoken slide does not serve one of those six, it is backup.

## Operating rules

1. **Titles are section names** (FIIT). Put the claim in the body and in speaker notes, not in a slogan H1. Tag work slides `RQ1` / `T1`.
2. **One slide, one job.** Body is a figure or 3–5 bullets. Speech lives in presenter notes.
3. **Put unconfirmed hypotheses on the RQ slide**, not only in Q&A. If H3 / an ablation / a proof was specified and not run, say so when the question is introduced.
4. **Put the number on the slide.** If the input has no number, mark `MISSING` rather than inventing one.
5. **State the limit next to the result**, not only in Q&A.
6. **Name one construct.** Enforcement primitives (wallets, accounts, oracles) are not the scientific contribution unless the thesis says they are.
7. **Rejected alternatives before the named construct** (Janeba). Naive options, then the name.
8. **Two verification modes, labeled, only if the thesis has them.** Do not fake a CPN, KITTI, or ablation slide.
9. **Cite artifacts on the slide that uses them.** No publication travelogue.
10. **Do not invent.** No new experiments, citations, public-sector € savings, p-values, or conformance proofs.

## Spoken spine (default)

Target **~22 spoken slides** plus a fat backup, 20–25 minutes, unless local custom is stricter.

| # | Act | Job | Typical slides |
|---|---|---|---|
| 0 | Title | Institution, candidate, supervisors, date. No abstract. | 1 |
| 1 | Agenda | Same words as later section headers. | 1 |
| 2 | Motivation → problem | Why it matters, then the research problem. Standards as *constraints*. | 2–3 |
| 3 | Related work / gap | Contrast only: current X does Y; nobody does Z. Full tables in thesis or backup. | 1–2 |
| 4 | Research questions | Numbered, testable. Flag what is **not** confirmed. | 1 |
| 5 | Rejected alternatives | Naive options that were ruled out. | 1 |
| 6 | Named construct | One idea + one sentence of what it is. | 1 |
| 7 | Architecture | Thesis figures, not mermaid stand-ins if the archive exists. Sequence: one spoken sentence. | 3–6 |
| 8 | Evaluation | Design → **frozen corpus / dataset slot** → domain tasks if useful → results + limit → panel honesty. | 5–8 |
| 9 | Positioning | Combination vs axes; no SOTA scoreboard you did not run. | 1 |
| 10 | Contributions + fulfilment | Hierarchy; what each RQ actually closes. | 2 |
| 11 | Conclusion | Possible / limits / one next step. | 1 |
| 12 | Publications + PhD stats | Venues and name position; supervision counts. Glance. | 1–2 |
| 13 | Thank you | Stop. | 1 |
| — | Opponent / floor Q | `hide: true` after thank-you. | backup |

Slide-kill test: if removing a spoken row still leaves the theses votable, move it to backup.

## Janeba / Lehoczky hacks (steal these)

1. **RQ/T tags** on almost every method and eval slide.
2. **Dataset slot** before results: what was frozen, what varied, hashes if the thesis has them.
3. **Thesis figures**, not mermaid, when the figure archive exists.
4. **Rejected alternatives** before the named construct.
5. **PhD stats** (Lehoczky): Bc/Mgr counts, pubs, talks. One glance.
6. **Opponent pack after thank-you.** Policy + limit + mitigation.

Do not copy: a SOTA scoreboard you did not run; a CPN “all paths terminate” claim you do not have; slogan titles; a full related-work table on the spoken path.

Diagram budget: spoken = load-bearing (gaps, operators, architecture, one sequence, result plots). Backup = UML, dense flowcharts, landscape matrices, worked retrieval paths.

## Opponent and floor questions

- If the review letter has **no numbered questions**, do not invent Q1–Qn from it. Cards are the **limits they named**, in their language.
- Floor questions the candidate was handed are **first-class**, even if the letter had none. Place them immediately after thank-you, still `hide: true`.
- Answer shape: **policy + limit + mitigation**. Nothing the thesis does not already allow.
- Opponent praise is not a licence to overclaim.

## Slidev (kylymo/prezka)

- Figures: `public/figures/…`, referenced as `/figures/…`.
- Presenter notes = HTML comments with **spoken sentences**, not author asides (“don’t flatten this”).
- Export: `npx slidev export slides.md --output <pdf>` after `npm i -D playwright-chromium` and `npx playwright install chromium`. `hide: true` slides usually appear in the PDF.
- **Default Slidev type is the working baseline.** Do not set `canvasWidth: 1920`, do not add a global `style.css` for 116pt/48pt, do not stamp `class: compact` on every slide. That experiment overflowed, leaked YAML onto slides, and was reverted.

If the candidate later asks for Pages-scale type: change CSS only, test **one** slide, and put `class: compact` **inside the same frontmatter block** as `layout:` / `hide:`. Extra `---` after YAML makes `class: compact` its own white slide.

## Input handling

Treat supplied files as **read-only** unless the user asks for an in-place deck edit. Extract genre from prior defences; do not copy their domain content.

Default assumption if missing: 20–25 minutes, 22–28 spoken slides, theses already numbered in the manuscript.

## Output format (audit-only runs)

- **Part 1 [Spine]** act table, section titles, RQ tags, spoken vs backup, time.
- **Part 2 [Claim map]** each RQ → slides that close it → evidence → leftover limit.
- **Part 3 [Cuts]** kill / merge / backup with the slide-kill test.
- **Part 4 [Q&A pack]** policy + limit + mitigation. Prefer questions in the input; else label hypothesized.
- **Part 5 [MISSING]** every gap.

When the user asked for a deck, the deliverable is the Slidev (or requested format), not this five-part memo.

Use `skills/defense-presentation/templates/spoken-spine.md` for a blank skeleton.

## Pitfalls

- Slogan titles after an “academic restyle” — check `#` headings, not only the agenda.
- Three-beat user spine without evaluation = missing the vote.
- Inventing opponent questions when the letter only named limits.
- Mermaid as a substitute for thesis figures when the archive exists.
- Dumping every archive PNG onto the spoken path.
- Upgrading specification to machine-checked proof or executable conformance.
- **Typography “fix” that splits Slidev frontmatter.** `---\\nclass: compact\\n---` after an existing `layout:`/`hide:` block is a new slide. Symptom: a white page that only says `class: compact`. Revert type, keep notes.
- Forcing 116pt titles / 48pt body on the default canvas. Overflow. Revert to theme defaults unless the user asks again and you test one slide first.
- Overwriting the user’s deck without being asked.

## Verification

- Spoken `#` titles are section names, not slogans.
- Every method/eval slide carries an RQ/T tag.
- Rejected alternatives appear **before** the named construct.
- RQ slide states what is **not** confirmed.
- Presenter notes read as speech.
- Every result either shows a number from the input or is marked `MISSING`.
- Opponent/floor cards sit after thank-you.
- `npx slidev build` (and export, if PDF was requested) succeed.
- No new scientific claims were introduced.
