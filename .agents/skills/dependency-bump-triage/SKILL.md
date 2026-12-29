---
name: dependency-bump-triage
description: Triage package upgrades by checking changelogs, lockfile diffs, security advisories, and smoke tests.
---

# Dependency Bump Triage

1. Read the diff of manifest + lockfile together (`package-lock.json`, `composer.lock`, `requirements.txt`).
2. Identify transitive major bumps and inspect official release notes for breaking changes.
3. Pin exact versions when reproducible builds matter; run the repository test suite and build check.
4. Never commit upgrade PRs that silently drop lockfile entries or disable TLS verification.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-security-migration-skills)*
