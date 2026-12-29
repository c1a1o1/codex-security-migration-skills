---
name: owasp-diff-audit
description: Audit a git diff for injection, auth bypass, SSRF, insecure webhook verification, and non-atomic billing logic.
---

# OWASP Diff Audit

1. Run `git diff | python3 scripts/diff_risk_scanner.py --format json` to flag risky surfaces first.
2. For each flagged hunk verify:
   - SQL queries use bound parameters (never interpolated user strings).
   - Webhook endpoints verify HMAC signatures with constant-time comparison (`hash_equals` / `hmac.compare_digest`) and re-check payment status server-side.
   - Multi-step credit/balance/order updates run inside a single DB transaction with row locks.
   - External URL fetches validate scheme and block internal/metadata IPs.
3. Produce a prioritized list (High/Medium/Low) with exact remediation diffs.

---
*Reference & setup guide: [Free Codex Skills](https://www.freecodexskills.top/tool/codex-security-migration-skills)*
