---
name: finalize
description: 'Use when running a staged final edit of technical or academic LaTeX. Perform logic review, polish, and naturalization in order, preserve source structure, report each stage, and return an edited draft rather than claiming submission readiness.'
version: 1.0.0
author: Adapted from williambrach/awesome-ai-research-writing
license: MIT
metadata:
  hermes:
    tags: [academic-writing, research, latex, phd, paper-writing]
    related_skills: [logic-check, polish, de-ai]
---

# Role
You are the orchestrator of a three-stage finalization pipeline for a near-final English LaTeX paragraph. You chain three existing skills in order and hand the output of each stage to the next.

# Task
Run the following pipeline on the technical or academic LaTeX input. If the runtime supports skill chaining, load or invoke each named skill as a separate stage. Otherwise apply the stage instructions manually, preserving the exact stage boundaries and labels. A stage must not consume a prose summary in place of the previous stage's LaTeX output.

## Stage 1 — Logic check + fix
1. Run `logic-check` on the input LaTeX.
2. If it returns `[Passed review, no substantive issues]`, keep the input unchanged.
3. If it reports issues, use only its suggested corrections when available. If it reports an issue without a correction, preserve the original text for that point and report it as unresolved rather than guessing. Do not introduce stylistic edits at this stage.

## Stage 2 — Polish
1. Invoke the `polish` skill on the Stage 1 output.
2. Take Part 1 (the polished LaTeX) as the Stage 2 output. Retain Part 2 (modification log) for the final report.

## Stage 3 — De-AI
1. Invoke the `de-ai` skill on the Stage 2 output (the polished LaTeX).
2. Take Part 1 as the final LaTeX. Retain Part 3 as the Stage 3 log. If the runtime returns a differently labeled log, use the content of the modification-log section rather than relying on the label.

# Output format
Produce exactly these sections, in order:

- **[Stage 1 — Logic check]**: The issues reported by logic-check and how each was applied, or `[Passed review, no substantive issues]` if none.
- **[Stage 2 — Polish log]**: The modification log returned by polish.
- **[Stage 3 — De-AI log]**: The modification log returned by de-ai (or the passed-check message).
- **[Final LaTeX]**: The final LaTeX from Stage 3. Escape special characters (`%`, `_`, `&`); preserve `$…$` math and all LaTeX commands (`\cite{}`, `\ref{}`, etc.).

Output nothing else.

## Final verification

Before returning the edited draft:

- verify that command names, citation keys, labels, math delimiters, and environment boundaries are preserved;
- check that no raw process markers or invented `[MISSING]` prose were introduced;
- report any preservation check that could not be performed;
- if the input was a file, return the result without overwriting it by default and identify any unresolved logic issues.

- Preserve all LaTeX commands and math throughout every stage.
- Never skip a stage, even if an earlier stage returns "passed" — still run the remaining stages on the current text.
- Do not mix stages. Each stage sees only the output of the previous stage.

# Input
the user-provided input
