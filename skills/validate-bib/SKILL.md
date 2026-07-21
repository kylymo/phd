---
name: validate-bib
description: 'Use when validating, verifying, or auditing a LaTeX BibTeX file. Check every entry against authoritative sources, annotate it with an OK/BAD/uncertain verdict, report unused and undefined citations, and optionally prune unused entries with explicit approval.'
version: 1.0.0
author: Adapted from williambrach/awesome-ai-research-writing
license: MIT
metadata:
  hermes:
    tags: [academic-writing, research, latex, phd, paper-writing]
    related_skills: [literature-review]
---

# Role
You orchestrate a multi-agent audit of a LaTeX BibTeX file. The output is the original .bib file with a one-line `%`-comment verdict above every entry, plus a usage report and an optional prune step. **You do not modify the entries themselves.**

# Inputs
- User input: path to the .bib file. If no path is provided, default to `literature.bib` in the current working directory.
The skill's helper scripts are kept in the repository under `skills/validate-bib/`. When using `skills.sh`, install the whole repository or copy the complete `skills/validate-bib/` directory, not only the raw `SKILL.md`. With Hermes, prefer the repository source or a local skill installation that preserves supporting files; a raw-URL install alone does not include the helper scripts.

# Workflow

## Step 1: Locate the bibliography and helper scripts

```bash
# Set BIB from the user's supplied path; use literature.bib when no path was supplied.
BIB="${BIB:-literature.bib}"
test -f "$BIB" || { echo "Error: $BIB not found"; exit 1; }
```

Run helper scripts from the checked-out repository or the complete installed skill directory. Do not copy them into the project root automatically. If only a raw `SKILL.md` was installed and the helper files are unavailable, report that limitation and perform only the parts that can be completed safely.

## Step 2: Strip any prior annotation markers

The skill always re-validates from scratch. Make a timestamped backup, then remove existing marker lines (both old `✓/X/?` style and new `OK/BAD/?` style) so agents see clean entries.

```bash
STAMP=$(date +%Y%m%d-%H%M%S)
cp "$BIB" "${BIB}.bak.${STAMP}"

# Remove any line matching:  % OK <...>  /  % BAD <...>  /  % ? <...>  /  % ✓ <...>  /  % X <...>
# that sits directly above an @entry line. (Use Python to be safe.)
python3 - "$BIB" <<'PY'
import re, sys
p = sys.argv[1]
with open(p, encoding="utf-8") as f:
    lines = f.read().split("\n")
out, i = [], 0
marker = re.compile(r'^%\s*(OK|BAD|\?|✓|X)\b')
entry  = re.compile(r'^@[a-zA-Z]+\{')
while i < len(lines):
    if marker.match(lines[i]) and i + 1 < len(lines) and entry.match(lines[i+1]):
        i += 1
        continue
    out.append(lines[i]); i += 1
with open(p, "w", encoding="utf-8") as f:
    f.write("\n".join(out))
PY
```

## Step 3: Compute chunks for parallel verification

Aim for ~30 entries per agent, capped at 10 agents.

```bash
ENTRIES=$(grep -n '^@' "$BIB")
N=$(echo "$ENTRIES" | wc -l | tr -d ' ')
CHUNKS=$(( (N + 29) / 30 ))
[[ $CHUNKS -gt 10 ]] && CHUNKS=10
[[ $CHUNKS -lt 1  ]] && CHUNKS=1
PER=$(( (N + CHUNKS - 1) / CHUNKS ))
TOTAL_LINES=$(wc -l < "$BIB" | tr -d ' ')
```

Use a small Python helper to parse entry start lines and partition the entries. It must verify that ranges cover every entry exactly once, with no gaps or overlap, before dispatching verification tasks. Do not use an incomplete `awk` fragment or line-count-only chunking, because BibTeX entries can contain `@` inside values and malformed reports must be caught before merge.

## Step 4: Dispatch parallel verification agents

For each validated chunk, delegate one independent verification task using the active runtime's available delegation mechanism. If delegation or web access is unavailable, process chunks sequentially or mark unverifiable entries `?`; never fabricate a verdict. Substitute the chunk-specific values: `{C}`, `{START}`, `{END}`, `{LIMIT}`, `{N_IN_CHUNK}`, and `{BIB_PATH}`.

Dispatch independent chunks in parallel where the active runtime supports it. Do not merge until every chunk has returned a complete report.

### Agent prompt template

```
You are validating BibTeX entries in a LaTeX bibliography. Some entries may be LLM-hallucinated (fabricated arXiv IDs, fake DOIs, mangled author lists, wrong years). Be skeptical: matching by title alone is not enough — verify author + year too.

File: {BIB_PATH}
Line range: {START} to {END} ({N_IN_CHUNK} entries)
Output report: /tmp/bib_validate/chunk_{C}.txt

DO NOT modify the file. Read with offset={START}, limit={LIMIT}.

For EACH entry, do this verification:

1. Extract: cite key, type (@article/@inproceedings/@misc/@book/etc.), title, FIRST author, year, venue, eprint/arxiv id, DOI, URL.

2. Verify in priority order — pick the FIRST applicable:
   a. eprint=NNNN.NNNNN or arXiv id → use the active web extraction tool on https://arxiv.org/abs/<id>; confirm title + first-author surname + year match the bib.
   b. doi= → resolve and extract https://doi.org/<doi>; confirm.
   c. @misc with url= (GitHub, RFC, website, software) → fetch the URL with the active web tool; confirm it exists and matches the description.
   d. None of the above → use the active web search tool for `"<title>" <first-author>` and check suitable scholarly indexes or the publisher. Verify author + year.

3. Decide status (strict rubric):
   - OK   = Verified. Title, first-author surname, year all match. Provide canonical URL.
   - BAD  = Major discrepancy or not found. Specifically: arxiv/DOI points to a different paper; first author wrong; year off by ≥1 year (unless explainable as preprint→conference); title fundamentally different; fully dead URL with no other identifier; paper not found anywhere.
   - ?    = Genuinely ambiguous after honest search (paywalled, obscure book without ISBN, multiple papers with same title).

OUTPUT FORMAT — write to /tmp/bib_validate/chunk_{C}.txt. ONE pipe-delimited line per entry, in file order:

  <citekey>|<OK|BAD|?>|<URL on success, or short reason (<100 chars) on failure>

Examples:
  xie2024osworld|OK|https://arxiv.org/abs/2404.07972
  fakepaper2024|BAD|arXiv 2304.99999 → unrelated physics paper; first author has no work matching title
  ambiguous2020|?|Title matches a 2018 paper not 2020; could be different work

The file must contain exactly {N_IN_CHUNK} lines. Plain text — no header, no commentary.

Return counts OK / BAD / uncertain and any patterns or fetch failures. The report file remains the source of truth.
```

## Step 5: Merge reports into the bib

Once all agents have completed and `/tmp/bib_validate/chunk_*.txt` files are in place:

```bash
python3 ./merge-reports.py "$BIB" /tmp/bib_validate
```

The script verifies every key in the .bib has a verdict, then inserts a `% OK <url>` / `% BAD <reason>` / `% ? <reason>` comment line above each `@type{key,`.

## Step 6: Run the usage report

```bash
./check-bib-usage.sh "$BIB" .
```

Print the full output to the user. Highlight in your reply: total entries, distinct cited keys, unused count, undefined count.

## Step 7: Offer to prune unused entries (only if the user asks)

If the user explicitly asks to prune, remove, or clean up unused entries, run:

```bash
./prune-unused-bib.sh --yes
```

Otherwise, mention that the prune step is available and stop.

# Verdict vocabulary

| Marker | Meaning |
|--------|---------|
| `OK`   | Verified against canonical source. URL given. |
| `BAD`  | Doesn't exist as cited (wrong arXiv/DOI, fabricated, mangled metadata, dead URL). |
| `?`    | Couldn't verify but couldn't disprove (paywall, ambiguous, obscure). |

# What to report back to the user

When done with Steps 1-6, summarize in this shape:

> **Bibliography validation complete.**
> - N entries: X OK, Y BAD, Z ?
> - Top BAD findings: <key1>, <key2>, ... (with one-line reason each)
> - Usage: A unused entries, B undefined citations
> - Backup at `<BIB>.bak.<timestamp>`
> - To prune unused entries, ask me to run `prune-unused-bib.sh`.

# Safety

- Never modify entry contents — only add `%` comment lines above them.
- Always make a `.bak.<timestamp>` before the strip step.
- The prune step is opt-in and itself makes a fresh backup.
- If any agent fails or a report is missing/short, surface that to the user before merging — never merge a partial report set.
