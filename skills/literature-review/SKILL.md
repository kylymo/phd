---
name: literature-review
description: 'Use when conducting a literature review, mapping prior work, comparing papers, finding research gaps, or preparing a related-work section. Build an evidence-backed search trail, paper matrix, synthesis, and calibrated gap claims without inventing citations or results.'
version: 1.0.0
author: Adapted for phd from Hermes research workflows
license: MIT
metadata:
  hermes:
    tags: [academic-writing, research, literature-review, related-work, papers, citations, phd]
    related_skills: [claims, validate-bib, structure, redteam]
---

# Literature Review and Research Landscape

## Overview

Conduct a reproducible, evidence-backed literature review rather than producing a list of papers or a plausible-sounding summary. The workflow separates discovery, verification, extraction, comparison, synthesis, and gap analysis. It is suitable for a focused related-work section, a thesis chapter, a research proposal, or an initial investigation of an unfamiliar topic.

The output must distinguish what a source explicitly reports from your interpretation and from open questions. Never invent a paper, citation, number, method, dataset, result, or consensus. If a claim cannot be verified from an authoritative source, label it as uncertain or omit it.

## When to use

Use when the user asks to:

- survey or review research on a topic;
- find related work for a paper, thesis, proposal, or grant;
- compare methods, datasets, benchmarks, or findings across papers;
- identify research gaps, disagreements, missing evaluations, or promising directions;
- turn a collection of papers into a synthesis or related-work section;
- check whether a claimed contribution is novel relative to prior work.

Do not use this as a substitute for systematic-review registration, a domain-specific meta-analysis, or expert judgment about clinical, legal, or safety-critical evidence. State those limitations when relevant.

## 1. Define the review question and scope

Before searching, turn the request into a review brief:

- **Question:** what exact claim, comparison, mechanism, or field boundary is being investigated?
- **Population/system:** which models, organisms, datasets, users, or environments are included?
- **Intervention/method:** what techniques or conditions are compared?
- **Comparator:** what baselines or alternative explanations matter?
- **Outcome:** what evidence would answer the question?
- **Time boundary:** publication date, version, or historical cutoff.
- **Source boundary:** peer-reviewed work, preprints, technical reports, theses, or all of these.
- **Language and access limits:** languages, full-text availability, and allowable sources.

If the user has not specified a scope, choose a reasonable narrow default and state it. Do not silently mix adjacent fields or compare papers whose tasks, data, or evaluation criteria are incompatible.

Completion criterion: the review brief can be stated in 3–6 sentences, including explicit inclusion and exclusion criteria.

## 2. Build a search strategy

Use more than one discovery route when the review matters:

1. **Keyword search:** combine canonical terms, synonyms, abbreviations, task names, methods, datasets, and known limitations.
2. **Seed-paper search:** identify a small number of high-relevance papers and inspect their references and later citations.
3. **Author or venue search:** use this when a subfield, lab, benchmark, or conference is central.
4. **Database cross-check:** compare results from at least two suitable indexes when possible, such as a scholarly search engine, arXiv, Semantic Scholar, OpenAlex, DBLP, PubMed, ACL Anthology, or a publisher index.

Record each query, source, date, filters, and result limit. Search broadly first, then narrow using the review brief. Search terms should include competing terminology, not only the user's preferred framing.

For machine-learning and computer-science topics, useful routes include:

- arXiv metadata and abstracts;
- Semantic Scholar or OpenAlex for references, citations, and related papers;
- DBLP or ACL Anthology for venue and bibliographic metadata;
- publisher or conference pages for the authoritative version;
- the paper PDF or HTML for methods, experiments, limitations, and exact claims.

Do not treat search ranking, citation count, or an abstract-only result as proof of quality or correctness.

Completion criterion: a search log exists with queries and sources, and the search includes at least one synonym, one competing approach, and one citation-chaining route.

## 3. Screen and select papers

Create a candidate list before writing prose. For every candidate, record:

- stable identifier: DOI, arXiv ID, PubMed ID, ACL Anthology ID, or canonical URL;
- title, authors, year, venue, and version;
- source type: peer-reviewed, preprint, technical report, thesis, dataset, or software;
- why it matches the review question;
- inclusion or exclusion decision and reason;
- whether the full text was inspected.

Deduplicate preprint, conference, journal, and revised versions. Prefer the version that contains the evidence being discussed, but preserve the relationship between versions. Do not count a preprint and its later publication as independent evidence.

Screen against the predefined criteria, not against whether a paper supports the expected conclusion. Include negative, null, contradictory, and replication results when they meet the scope.

Completion criterion: every included and excluded candidate has a recorded decision, and duplicate versions are linked rather than counted twice.

## 4. Verify source identity and metadata

Before extracting substantive claims, verify each included paper using an authoritative source:

- DOI resolver or publisher page for published papers;
- the paper's official proceedings or journal record;
- arXiv abstract/PDF for arXiv work;
- ACL Anthology, DBLP, PubMed, or another domain index when appropriate.

Cross-check at least title, first author, year, and stable identifier. Note version differences, corrections, retractions, withdrawals, and missing metadata. Citation counts are time-dependent and should be timestamped if reported.

A search result snippet, review article, blog post, or another paper's citation is a discovery lead, not sufficient verification for a central claim.

Completion criterion: every paper used in the final synthesis has a stable identifier and a verified bibliographic record.

## 5. Extract evidence into a comparison matrix

Read the abstract for triage, then inspect the relevant sections, tables, figures, appendices, and supplementary material. Build a matrix before drafting conclusions. Use `N/A` or `not reported`, never a guessed value.

Recommended columns:

| Field | What to record |
|---|---|
| Citation key / stable ID | DOI, arXiv ID, or canonical URL |
| Research question | What the paper actually asks |
| Main contribution | Method, dataset, analysis, benchmark, theory, replication, or negative result |
| Setting | Data, model, task, domain, language, environment, and scale |
| Comparator | Baselines and whether they were tuned or matched fairly |
| Evaluation | Metrics, protocol, splits, random seeds, statistical tests, and uncertainty |
| Main evidence | Exact table, figure, section, theorem, or page |
| Result | Reported result with units and conditions, not a vague paraphrase |
| Limitations | Authors' limitations plus evidence-based concerns |
| Relation to other work | Extends, contradicts, replicates, or depends on which papers |
| Confidence | High, medium, or low, with a reason |

Separate **reported evidence** from **reviewer interpretation**. Quote or paraphrase closely enough that another reader can locate the source. Preserve the conditions attached to a result: a claim that holds on one dataset, model family, or evaluation protocol must not be generalized silently.

Completion criterion: each synthesis claim maps to one or more matrix rows and a precise source location.

## 6. Compare papers fairly

Normalize the comparison before ranking methods or claiming progress. Check:

- same task definition and output target;
- same dataset version, preprocessing, split, and leakage controls;
- same compute, model scale, training data, and tuning budget where relevant;
- same evaluation metric and aggregation rule;
- statistical uncertainty, repeated runs, and significance tests;
- whether a result is in-distribution, out-of-distribution, synthetic, or real-world;
- whether the baseline is a strong and properly tuned implementation;
- whether later work changes the problem or evaluation rather than strictly improving the method.

Do not produce a leaderboard from incomparable numbers. When normalization is impossible, compare qualitatively and explain why. Citation count, venue prestige, and recency may describe visibility, but they are not evidence that a method works better.

Completion criterion: every cross-paper comparison states the conditions that make it valid or the incompatibilities that prevent a quantitative comparison.

## 7. Synthesize by themes, not paper order

Group the literature by research question, mechanism, methodological choice, or line of evidence. A useful synthesis paragraph usually answers:

1. What is the established finding or capability?
2. Which methods or explanations account for it?
3. Where do results disagree, and what condition explains the disagreement?
4. What evidence is missing or weak?
5. Why does that matter for the current research question?

Use chronological order only when the historical progression itself is important. Avoid one-sentence summaries of papers that leave the reader to infer the comparison. Each paragraph should compare at least two sources or explain why one source is foundational.

Use calibrated language:

- **Shows / establishes:** only for strong, directly supported evidence under stated conditions.
- **Reports / finds:** for a paper's own result without endorsing generality.
- **Suggests / is consistent with:** when evidence is limited or multiple explanations remain.
- **Does not resolve:** when a question remains open.
- **No evidence was found in the searched scope:** instead of claiming that no evidence exists.

Completion criterion: the synthesis is organized around themes and disagreements, with source citations attached to the claims they support.

## 8. Identify and test research gaps

A gap is not simply a topic that has fewer papers. Classify the gap:

- **Empirical:** a setting, population, dataset, baseline, scale, or robustness condition is missing.
- **Methodological:** existing evaluations cannot distinguish competing explanations or have a shared confound.
- **Theoretical:** an observation lacks a mechanism, formalization, or boundary condition.
- **Reproducibility:** code, data, protocol, seeds, or implementation details are unavailable.
- **Contradiction:** credible studies disagree and the source of disagreement is unresolved.
- **Translation:** a method works in a benchmark setting but has not been tested in the target setting.
- **Negative-result gap:** failed, null, or boundary-condition results are underreported.

For each proposed gap, provide:

- evidence that the gap exists in the searched scope;
- the exact papers or evaluations that leave it open;
- why the gap matters;
- the smallest study or analysis that could reduce the uncertainty;
- alternative explanations and what would falsify the gap claim.

Do not claim "no prior work" unless the search is genuinely systematic and the scope supports that statement. Prefer: "Within the searched databases, terms, and cutoff, we found no study that..." Distinguish absence of evidence from evidence of absence.

Completion criterion: every gap is bounded by a search scope and paired with a concrete test, not merely a suggestion for future work.

## 9. Draft the deliverable

Choose the output based on the user's goal:

### Review brief

- question and scope;
- search log and selection criteria;
- included-paper count and source types;
- thematic synthesis;
- disagreements and limitations;
- bounded research gaps;
- bibliography or source table.

### Related-work section

- organize by themes, not paper-by-paper chronology;
- cite primary sources at the point of each claim;
- state the unresolved limitation that motivates the current work;
- avoid claiming novelty beyond the reviewed scope;
- preserve the user's citation format and LaTeX commands if editing LaTeX.

### Paper comparison

- use a matrix or table;
- report conditions alongside results;
- mark values not reported or not comparable;
- separate factual extraction from judgment.

### Research map

- nodes: methods, datasets, findings, or schools of thought;
- edges: extends, compares, contradicts, replicates, or depends on;
- label evidence strength and unresolved links;
- provide the underlying source list so the map is auditable.

Always include a compact limitations note: search coverage, access restrictions, date cutoff, database bias, version ambiguity, and any fields not independently verified.

## Citation and provenance rules

- Cite the primary paper for a method or result whenever possible.
- Cite a survey for orientation, not as a replacement for primary evidence.
- Keep citation keys stable and verify them before writing a `.bib` entry.
- Do not infer a paper's result from its title, abstract, citation context, or an AI summary alone.
- Do not fabricate page numbers, table numbers, DOI strings, URLs, or publication venues.
- If sources conflict, report the conflict and inspect methods before choosing an explanation.
- Timestamp dynamic metadata such as citation counts, repository activity, or benchmark rankings.
- Preserve a source URL or identifier for every non-obvious factual statement.

## Common pitfalls

1. **Search-result laundering:** treating snippets or generated summaries as evidence. Open and verify the source.
2. **Citation dumping:** listing papers without explaining how their findings relate. Synthesize by theme and disagreement.
3. **Preprint double counting:** linking versions and count them as one line of evidence.
4. **Unfair comparisons:** ranking numbers from different datasets, protocols, or compute budgets.
5. **Novelty inflation:** claiming "first" or "no prior work" from a narrow search.
6. **Confirmation bias:** excluding negative or contradictory studies because they weaken the expected story.
7. **Abstract-only conclusions:** using an abstract to assert details found only in methods, tables, or supplements.
8. **False precision:** filling missing values with estimates or silently converting qualitative claims into numbers.
9. **Gap by popularity:** calling a low-citation or recent area a research gap without checking coverage and evidence.
10. **Unbounded scope:** continuing to search indefinitely. Stop when the stated criteria are met, new searches yield mostly duplicates, and remaining uncertainty is documented.

## Verification checklist

- [ ] Review question, inclusion criteria, exclusion criteria, and date cutoff are explicit.
- [ ] Search queries, databases, dates, and filters are recorded.
- [ ] At least one seed-paper citation chain or equivalent related-work route was used.
- [ ] Included papers have verified metadata and stable identifiers.
- [ ] Duplicate versions are linked and not double counted.
- [ ] Every central claim maps to a source and a precise evidence location.
- [ ] Cross-paper comparisons account for task, data, protocol, baseline, and uncertainty differences.
- [ ] Negative, null, contradictory, and replication evidence was considered when in scope.
- [ ] Gaps are bounded by the searched scope and paired with a concrete test.
- [ ] Dynamic facts are timestamped.
- [ ] Missing information is marked as not reported or uncertain, never guessed.
- [ ] The final bibliography and citation keys were checked before delivery.
- [ ] Search limitations and access restrictions are disclosed.
