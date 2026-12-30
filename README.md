# Codex Security & Migration Skills

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)
[![Directory](https://img.shields.io/badge/Directory-freecodexskills.top-0f766e)](https://www.freecodexskills.top)

A **compositional Codex CLI security & refactoring pack** combining four `SKILL.md` playbooks with a zero-dependency Python unified-diff risk scanner (`scripts/diff_risk_scanner.py`) for catching payment, webhook, SQL, auth, and secret regressions before merge.

> Curated alongside the [Free Codex Skills Directory](https://www.freecodexskills.top) — explore more Codex security skills, migration guides, and `AGENTS.md` blueprints.

## What's Inside

| Component | Path | Problem Solved |
|---|---|---|
| Diff Risk Scanner CLI | [`scripts/diff_risk_scanner.py`](scripts/diff_risk_scanner.py) | Scores unified diffs for auth, SQL, webhook, payment, and secret risks |
| OWASP Diff Audit Skill | [`.agents/skills/owasp-diff-audit/SKILL.md`](.agents/skills/owasp-diff-audit/SKILL.md) | Structured security review scoped to changed lines |
| Zero-Downtime Migration Skill | [`.agents/skills/zero-downtime-migration/SKILL.md`](.agents/skills/zero-downtime-migration/SKILL.md) | Expand-contract DB schema migration playbook with rollback |
| Dependency Bump Triage Skill | [`.agents/skills/dependency-bump-triage/SKILL.md`](.agents/skills/dependency-bump-triage/SKILL.md) | Safe major/minor upgrade audit and lockfile verification |
| Dead Code Pruner Skill | [`.agents/skills/dead-code-pruner/SKILL.md`](.agents/skills/dead-code-pruner/SKILL.md) | Removes verified unused symbols without breaking dynamic callers |

## Quick Usage

```bash
git clone https://github.com/c1a1o1/codex-security-migration-skills.git
cd codex-security-migration-skills
python3 scripts/validate.py

# Scan your current git diff:
git diff | python3 scripts/diff_risk_scanner.py --format markdown
```

> **More in this category:** Browse **105+ free Codex Security Audits skills** (866+ total in the directory) on [Free Codex Skills](https://www.freecodexskills.top/category/security-audits).

## Live Setup Guide, Interactive Tools & More

- **Setup Guide & Overview**: [Free Codex Skills — codex-security-migration-skills](https://www.freecodexskills.top/tool/codex-security-migration-skills)
- **Browse Category**: [Security Audits on Free Codex Skills](https://www.freecodexskills.top/category/security-audits)
- **Free Interactive Tools**: [Token Calculator, Config Generator & Quota Reset Estimator](https://www.freecodexskills.top/tools)
- **Guides & Playbooks**: [Practical setup guides on Free Codex Skills](https://www.freecodexskills.top/guides)
- **Submit or Request Custom Work**: [Submit a skill](https://www.freecodexskills.top/submit) · [Custom engineering & integrations](https://www.freecodexskills.top/custom-dev)
