#!/usr/bin/env python3
"""Zero-dependency unified diff risk scanner for PR & Codex CLI workflows."""
import argparse
import json
import re
import sys

RULES = [
    ("sql_string_concat", "HIGH", 3, re.compile(r"(?:SELECT|INSERT|UPDATE|DELETE)\s+.*(?:\+\s*\w|\$\{|['\"]\s*\.\s*\$)", re.I)),
    ("shell_exec", "HIGH", 3, re.compile(r"\b(?:shell_exec|passthru|eval\s*\(|subprocess\.(?:Popen|run).*shell\s*=\s*True)", re.I)),
    ("webhook_payment", "MEDIUM", 2, re.compile(r"\b(?:webhook|callback|hmac|signature|credited|balance|refund)\b", re.I)),
    ("tls_disabled", "HIGH", 3, re.compile(r"(?:CURLOPT_SSL_VERIFYPEER\s*=>\s*false|verify\s*=\s*False|rejectUnauthorized\s*:\s*false)", re.I)),
    ("secret_literal", "HIGH", 4, re.compile(r"(?:sk_live_[A-Za-z0-9]{12,}|AKIA[0-9A-Z]{16}|BEGIN (?:RSA |EC )?PRIVATE KEY)")),
]


def scan_diff(text):
    current_file = "unknown"
    findings = []
    score = 0
    for ln in text.splitlines():
        if ln.startswith("+++ b/"):
            current_file = ln[6:].strip()
            continue
        if not ln.startswith("+") or ln.startswith("+++"):
            continue
        added = ln[1:]
        for rule_id, severity, weight, pat in RULES:
            if pat.search(added):
                findings.append({
                    "file": current_file,
                    "rule": rule_id,
                    "severity": severity,
                    "weight": weight,
                    "snippet": added.strip()[:120],
                })
                score += weight
    level = "HIGH" if score >= 6 else ("MEDIUM" if score >= 2 else "LOW")
    return {"score": score, "level": level, "findings": findings}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?", help="Optional diff file path; reads stdin if omitted")
    ap.add_argument("--format", choices=["json", "markdown"], default="json")
    args = ap.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    res = scan_diff(text)
    if args.format == "json":
        print(json.dumps(res, indent=2))
    else:
        print(f"## Diff Risk Summary: {res['level']} (score={res['score']})")
        if not res["findings"]:
            print("- No risk patterns detected.")
        for item in res["findings"]:
            print(f"- **[{item['severity']}]** `{item['file']}` — `{item['rule']}`: `{item['snippet']}`")


if __name__ == "__main__":
    main()
