#!/usr/bin/env python3
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def check_skill(rel):
    with open(os.path.join(ROOT, rel), "r", encoding="utf-8") as f:
        txt = f.read()
    m = re.match(r"^---\n(.*?)\n---\n", txt, re.S)
    assert m and "name:" in m.group(1) and "description:" in m.group(1), f"Bad frontmatter: {rel}"


def main():
    for s in [
        ".agents/skills/owasp-diff-audit/SKILL.md",
        ".agents/skills/zero-downtime-migration/SKILL.md",
        ".agents/skills/dependency-bump-triage/SKILL.md",
        ".agents/skills/dead-code-pruner/SKILL.md",
    ]:
        check_skill(s)

    scanner = os.path.join(ROOT, "scripts/diff_risk_scanner.py")
    sample = os.path.join(ROOT, "tests/sample.diff")
    r = subprocess.run([sys.executable, scanner, sample, "--format", "json"], text=True, capture_output=True)
    assert r.returncode == 0, r.stderr
    data = json.loads(r.stdout)
    rules = {f["rule"] for f in data["findings"]}
    assert "sql_string_concat" in rules and "tls_disabled" in rules and "webhook_payment" in rules, rules
    assert data["level"] == "HIGH", data
    print("codex-security-migration-skills: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
