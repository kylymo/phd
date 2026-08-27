---
name: thesis-review
description: 'Use when validating a doctoral dissertation or major research thesis before submission. Reconstruct the scientific argument, test formal and empirical support, separate contribution types, and produce evidence-linked revision findings.'
version: 1.0.0
author: Adapted from opponent-review principles
license: MIT
metadata:
  hermes:
    tags: [dissertation, thesis, academic-review, research-methodology, validation]
    related_skills: [claims, literature-review, redteam, logic-check, structure, defense-presentation]
---

# Thesis Review

## Overview

Act as a skeptical but constructive dissertation opponent. Validate whether the thesis exposes a coherent scientific problem, derives a defensible contribution, and connects its formal, architectural, implementation, and experimental work into one auditable research argument.

This is a validation skill, not a prose-polishing or thesis-rewriting skill. Report what the supplied material supports, what it leaves unresolved, and the smallest concrete evidence or clarification needed to close each gap. Never infer a contribution merely because a component sounds sophisticated.

## When to Use

Use when reviewing a complete dissertation, a thesis chapter set, a defense draft, a major-revision response, or opponent feedback that must be converted into an evidence-linked revision program.

Do not use as the only review for a narrow grammar pass, bibliography-only validation, or a domain-specific proof audit. Combine it with `redteam` for experimental threats, `logic-check` for local contradictions, `claims` for claim compression, and `defense-presentation` when the deliverable is a viva deck rather than a manuscript revision.

## Opponent Feedback to Revision Program

When supplied with opponent, committee, or reviewer feedback, first extract the reusable scientific concerns instead of copying the reviewer's wording into a long checklist. Group overlapping comments under the claim or inference they threaten, then classify each item:

- **P0 — assessability risk:** the reader cannot reconstruct the problem, contribution, methodology, semantic boundary, or evidence for a central claim;
- **P1 — defensibility risk:** the argument is reconstructable but novelty, formal scope, architecture, related work, controls, or interpretation remains weak;
- **P2 — presentation/reproducibility risk:** terminology, figures, tables, artifacts, overflow, stale files, or documentation obstruct verification without changing the core method.

For every extracted concern, produce a revision item with these fields:

| Field | Required content |
|---|---|
| Reviewer concern | Short neutral abstraction, not a copied rhetorical complaint |
| Evidence/location | Page, section, figure, table, quote, or missing artifact |
| Threatened claim | The exact scientific, formal, architectural, empirical, or presentation claim at risk |
| Revision action | The smallest concrete text, analysis, experiment, artifact, or restructuring change |
| Acceptance criterion | A checkable condition showing the concern is addressed |
| Validation | Build, formal check, control, rerun, expert protocol, audit, or visual inspection |
| Status | Planned, in progress, blocked, complete, or rejected with reason |

Separate **clarification** from **new evidence**. A definition, scope boundary, table, or argument restructure may resolve a clarification; do not promise a new experiment unless the feedback identifies a claim that the current evidence cannot support. If new evidence is infeasible, narrow or qualify the claim and record the limitation.

Build the response matrix in dependency order:

1. problem, gap, research questions/hypotheses, and contribution;
2. methodology, assumptions, semantic scope, and threat model;
3. formal model, architecture, related work, and novelty boundary;
4. evaluation design, controls, metrics, human involvement, and artifacts;
5. conclusions, limitations, terminology, figures, tables, and formatting.

Do not begin with prose polishing or cosmetic cleanup when a P0 link is missing. A revision program is complete only when every substantive comment maps to a matrix item, every central RQ maps to a method and criterion, and each item has a concrete acceptance test.

Use the repository template at `skills/thesis-review/templates/reviewer-response-matrix.md` when a response table or tracked revision plan is requested. Adapt its rows to the supplied thesis; do not fill unknown locations, results, or statuses by inference.

## Operating Rules

1. **Evidence first.** Cite a page, section, figure, table, equation, experiment, or quoted passage for every substantive finding. If the input is incomplete, label the result a review question rather than inventing a defect.
2. **Calibrate certainty.** Distinguish `supported`, `partially supported`, `unclear`, and `unsupported`. Do not upgrade a plausible interpretation into the author's contribution.
3. **Separate work types.** Classify each major item as scientific contribution, formal result, architectural design, implementation artifact, evaluation method, empirical result, or presentation/background. A prototype is not automatically a scientific contribution.
4. **Trace the argument.** Reconstruct this chain explicitly: problem context → precise problem → limitations of existing approaches → gap → research questions/hypotheses → contribution → method → evaluation criteria → results → significance.
5. **Prefer decisive checks.** Identify the one or two claims carrying most of the thesis and test those first. Do not bury central risks under a long list of cosmetic issues.

## 1. Reconstruct the Scientific Core

Extract and compare the following statements from the thesis:

- **Problem:** What concrete limitation or unanswered question matters, for whom, and under what conditions?
- **Scope and terminology:** Are central terms defined operationally and used consistently? Flag terms that shift between architecture, ecosystem, historical phase, and abstract metaphor.
- **Gap:** Is the gap demonstrated against the state of the art, or merely asserted? Separate adoption barriers, engineering limitations, theoretical gaps, and disconnected concerns.
- **Questions or hypotheses:** Are they falsifiable or otherwise evaluable? Do aims follow from the problem and lead to the experiments?
- **Contribution:** What is genuinely new, and what is supporting engineering or reuse of established methods?
- **Significance:** What belief, capability, or practice changes if the results are correct?

Write the reconstructed chain in one compact diagram or table. Mark every missing link. Completion criterion: a reader unfamiliar with the thesis can identify the central claim and how each major chapter supports it.

## 2. Validate Formal Concepts and Semantic Claims

For every formal model, rule system, language, policy, or representation:

- State its inputs, outputs, allowed expressions, assumptions, and operational boundaries.
- Identify what is syntactic versus semantic. Do not accept words such as `intent`, `understanding`, `correct`, `trust`, `safe`, or `trace quality` without an observable or formal criterion.
- Check expressive power and computational limits: what can be represented, decided, verified, or executed; what is undecidable, incomplete, approximate, probabilistic, or dependent on human judgment?
- Test missing, contradictory, exceptional, adversarial, and unforeseen evidence.
- Check provenance, versioning, and context: can the same input be interpreted differently by independent agents, and how is divergence detected, reconciled, constrained, or tolerated?
- Compare the model with established formalization and verification approaches. State the precise delta rather than treating the existence of a new notation as novelty.

For each semantic claim, demand an end-to-end scenario: origin of the expression → representation → processing across layers → authorization or execution → recorded evidence → verification of fidelity. Completion criterion: the thesis states what correctness means and how it can be tested without relying on an undefined human notion of understanding.

## 3. Validate Architecture and Design Logic

Audit the architecture at three levels:

1. **Conceptual:** why the decomposition exists and which concern each layer addresses.
2. **Concrete:** components, interfaces, data/control flows, trust boundaries, and failure handling.
3. **Operational:** how the design behaves in the scenarios used for validation.

For each design decision, ask:

- What requirement or threat led to it?
- Which alternative was considered and why was it rejected?
- Which guarantees are provided, under which assumptions?
- Which part is novel versus an implementation choice?
- Does the architecture preserve the relevant semantics and provenance across transformations?

Require separate diagrams when one overloaded figure cannot show conceptual structure, deployed components, and information flow clearly. Completion criterion: every architectural layer and important rule has a named responsibility, boundary, rationale, and validation link.

## 4. Validate Methodology and Experimental Controls

Require an explicit methodology section or equivalent structure covering research design, construction method, assumptions, threat model, controls, and evaluation criteria. Check that threat models are derived from the problem rather than selected opportunistically.

Build an experiment matrix with columns:

| Experiment | Claim tested | Purpose | Conditions | Controls/baselines | Variables | Repetitions/participants | Metric and definition | Result | Limitation |
|---|---|---|---|---|---|---|---|---|---|

Then check:

- Every central claim has at least one direct test and, where practical, an independent line of evidence.
- Baselines are named, strong, fairly tuned, and given comparable effort.
- Multi-component methods have isolating ablations.
- Sampling, selection, preregistration or post-hoc status, reruns, uncertainty, effect sizes, and statistical procedures match the claim strength.
- Qualitative examples are sampled fairly; one example cannot support a systematic claim.
- Metrics have definitions, measurement procedures, units, and interpretation rules.
- The reader can tell whether people, experts, agents, or automated evaluators participated and what protocol governed them.
- Model, dataset, software, configuration, and random-seed details are sufficient for reproduction.

Flag experiments that only confirm the preferred explanation and cannot distinguish plausible alternatives. Completion criterion: the experiment matrix explains how the results could have falsified or weakened each major claim.

## 5. Check Results, Conclusions, and Novelty

For every conclusion, record:

- exact claim;
- evidence pointer;
- strongest warranted strength (`existence-proof`, `comparative`, `systematic`, `mechanistic`, `guarantee`, or `hedged`);
- plausible alternative explanation;
- limitation or boundary condition;
- whether the conclusion is scientific, architectural, engineering, or presentational.

Check that conclusions do not exceed the design, that negative or ambiguous outcomes are preserved, and that the state-of-the-art delta is explicit. Identify the central novelty in one sentence and list nearby work that is not novel. Treat “integration” as a contribution only when the thesis demonstrates a non-obvious, necessary, and evaluated capability rather than a collection of components.

## 6. Audit Organization and Presentation as Scientific Infrastructure

Check whether background and history lead to the problem rather than replace it. Compress material that does not support a research decision, and distinguish state of the art from general tutorial content. Ensure aims do not introduce the problem for the first time after the introduction.

Audit terminology, abbreviations, cross-references, figure/table readability, consistent visual conventions, page overflow, and whether every figure or table has a scientific purpose. Presentation findings are serious when they prevent a reader from reconstructing the method or evidence, not merely because a style preference differs.

## Output Format

Produce exactly these sections:

### Part 1 — Executive Verdict
- Overall status: `ready`, `revision required`, or `not assessable from supplied material`.
- Central contribution as currently evidenced.
- One-sentence reason for the verdict.

### Part 2 — Scientific Argument Map
A compact table with: link in the chain, thesis evidence, status, and required clarification/evidence.

### Part 3 — Findings
Numbered findings, ordered by risk. Each contains:
- **Severity:** `fatal`, `serious`, or `minor`.
- **Location/evidence:** exact section/page/figure/table/quote.
- **Issue:** the evidence-grounded concern.
- **Why it matters:** which claim or inference it threatens.
- **Concrete fix:** one feasible revision, analysis, experiment, or definition.
- **Confidence:** high, medium, or low.

### Part 4 — Claim–Evidence Matrix
List each major claim with evidence, warranted strength, alternative explanation, and missing control or limitation.

### Part 5 — Revision Order
Give the smallest ordered set of changes that would make the thesis assessable and then defensible. Put scientific logic before prose and cosmetics.

### Part 6 — Open Questions
List only questions that cannot be answered from the supplied material and that could change the verdict.

## Common Pitfalls

1. Treating a broad historical narrative as a problem formulation.
2. Calling a system integration novel without identifying the necessary scientific insight and comparing against prior art.
3. Accepting “semantic understanding” without a correctness criterion, representation boundary, or failure policy.
4. Confusing formal validity with faithful interpretation of meaning.
5. Listing experiments without mapping them to claims, controls, metrics, and falsifying outcomes.
6. Demanding universal p-value or sample-size thresholds instead of calibrating evidence to the claim and design.
7. Raising generic complaints such as “more experiments are needed” without naming the claim, missing control, and feasible fix.
8. Over-focusing on typography before the problem, method, and evaluation logic are reconstructable.

## Verification Checklist

- [ ] Central problem, gap, questions/hypotheses, contribution, method, and evaluation are separately identified.
- [ ] The full argument chain has no unmarked missing link.
- [ ] Scientific, formal, architectural, implementation, and empirical contributions are separated.
- [ ] Semantic/formal claims specify representations, boundaries, assumptions, and correctness criteria.
- [ ] At least one end-to-end scenario traces input through interpretation to outcome and verification.
- [ ] Every major claim is linked to evidence, controls, metrics, and limitations.
- [ ] Alternative explanations and falsifying conditions are recorded.
- [ ] Novelty is stated as a delta against the state of the art.
- [ ] Conclusions are no stronger than the evidence.
- [ ] Revision priorities put scientific structure and validity before presentation cleanup.
