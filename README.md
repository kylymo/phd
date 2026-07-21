# phd

Portable academic research-writing skills adapted from [awesome-ai-research-writing](https://github.com/williambrach/awesome-ai-research-writing) for Hermes Agent and the open Agent Skills ecosystem.

These skills are designed for PhD and ML research workflows: paper editing, claim compression, structure audits, red-team review, bibliography validation, and LaTeX finalization. They are deliberately user-invoked where editing could change a draft.

## Skills

| Skill | Use when |
|---|---|
| `claims` | Compress results into defensible claims and a paper narrative |
| `de-ai` | Make mechanical academic English sound natural while preserving LaTeX |
| `finalize` | Run logic check, polish, and de-AI as a staged pipeline |
| `logic-check` | Find only fatal logic, terminology, and severe grammar issues |
| `polish` | Deep-polish an English LaTeX paragraph |
| `prune` | Decide which paragraphs to keep, tighten, move, or cut |
| `redteam` | Stress-test claims, evidence, baselines, ablations, and limitations |
| `shorten` | Trim roughly 5–15 words without losing information |
| `structure` | Audit abstracts and introductions against role templates |
| `validate-bib` | Verify BibTeX entries and report citation usage |

## Install with skills.sh

Install every skill from this repository:

```bash
npx skills add kylymo/phd
```

Install one skill:

```bash
npx skills add kylymo/phd --skill redteam
```

Install globally with the CLI's supported global flag:

```bash
npx skills add kylymo/phd -g
```

## Install with Hermes Agent

Hermes can install an individual skill directly from its raw URL:

```bash
hermes skills install https://raw.githubusercontent.com/kylymo/phd/main/skills/redteam/SKILL.md
```

For Hermes, install each selected skill from its raw URL. Repeat the command with another skill path as needed.

## Design notes

- Each package contains a standard `SKILL.md` with `name` and `description` frontmatter.
- Supporting scripts are kept inside `skills/validate-bib/`.
- No upstream submodules or third-party skill code is bundled.
- The original upstream repository remains the source inspiration; this repository is an adaptation, not a claim of authorship.

## Verification

Validate all skill frontmatter and check whitespace with:

```bash
python3 - <<'PY'
from pathlib import Path
import yaml
for p in Path('skills').glob('*/SKILL.md'):
    text=p.read_text()
    assert text.startswith('---\n') and '\n---\n' in text
    fm=yaml.safe_load(text[4:text.index('\n---\n',4)])
    assert fm.get('name') and fm.get('description')
    assert len(text) <= 100_000
    print('OK', p)
PY
git diff --check
```

## License

MIT for this adaptation and repository documentation. Individual upstream-derived skill content remains subject to the terms and attribution of its source project.
