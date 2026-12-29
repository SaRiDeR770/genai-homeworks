"""Prepared tool for the Demo Shop QA agents (stdlib only).

Commands:
  collect              read test-cases.md, check the site is up, write runtime/cases.json
  check --stage run    validate runtime/results.json written by qa-executor
  flagged              list cases the reviewer must look at
  check --stage final  validate runtime/review.json written by qa-reviewer
  report               build runtime/report.html
"""
import argparse
import html
import json
import re
import shutil
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNTIME = ROOT / "runtime"
CASES = RUNTIME / "cases.json"
RESULTS = RUNTIME / "results.json"
REVIEW = RUNTIME / "review.json"
REPORT = RUNTIME / "report.html"
SITE_URL = "http://127.0.0.1:8013/"

STATUSES = {"passed", "failed", "blocked", "needs_human"}
FLAGGED = {"failed", "blocked", "needs_human"}
SEVERITIES = {"high", "normal", "low"}
RERUN = {"confirmed", "not_reproduced", "not_run"}


def fail(errors):
    print("CHECK FAILED")
    for e in errors:
        print(" -", e)
    sys.exit(1)


def load_json(path, name):
    if not path.exists():
        fail([f"{path.relative_to(ROOT)} not found ({name} has not written it yet)"])
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        fail([f"{path.relative_to(ROOT)} is not valid JSON: {e}"])


def text(value):
    return isinstance(value, str) and value.strip() != ""


def parse_cases(md):
    cases, current, section = [], None, None
    for raw in md.splitlines():
        line = raw.rstrip()
        m = re.match(r"^## (TC-\d+)\s+(.+)$", line)
        if m:
            current = {"id": m.group(1), "title": m.group(2).strip(),
                       "preconditions": "", "steps": [], "expected": []}
            cases.append(current)
            section = None
            continue
        if current is None:
            continue
        if line.startswith("Preconditions:"):
            current["preconditions"] = line.split(":", 1)[1].strip()
        elif line.strip() == "Steps:":
            section = "steps"
        elif line.strip() == "Expected:":
            section = "expected"
        elif section == "steps" and re.match(r"^\d+\.\s", line):
            current["steps"].append(re.sub(r"^\d+\.\s+", "", line))
        elif section == "expected" and line.startswith("- "):
            current["expected"].append(line[2:].strip())
    return cases


def cmd_collect(_):
    try:
        with urllib.request.urlopen(SITE_URL, timeout=3) as r:
            if r.status != 200:
                raise OSError(f"HTTP {r.status}")
    except OSError as e:
        fail([f"Demo Shop is not reachable at {SITE_URL} ({e}).",
              "Ask the human to start it: python3 -m http.server 8013 --bind 127.0.0.1 --directory site"])
    source = ROOT / "test-cases.md"
    cases = parse_cases(source.read_text(encoding="utf-8"))
    errors = []
    ids = [c["id"] for c in cases]
    if not cases:
        errors.append("no test cases found in test-cases.md")
    if len(ids) != len(set(ids)):
        errors.append("duplicate test case IDs in test-cases.md")
    for c in cases:
        if not c["steps"] or not c["expected"]:
            errors.append(f"{c['id']}: steps or expected results are missing")
    if errors:
        fail(errors)
    RUNTIME.mkdir(exist_ok=True)
    old = [p for p in (RESULTS, REVIEW, REPORT) if p.exists()]
    if old:
        archive = RUNTIME / "archive" / datetime.now().strftime("%Y%m%d-%H%M%S")
        archive.mkdir(parents=True)
        for p in old:
            shutil.move(str(p), archive / p.name)
        print(f"Previous run moved to {archive.relative_to(ROOT)}")
    CASES.write_text(json.dumps({"source": "test-cases.md", "site": SITE_URL, "cases": cases},
                                indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Collected {len(cases)} cases: {', '.join(ids)}")
    print(f"Saved {CASES.relative_to(ROOT)}")


def check_run():
    cases = load_json(CASES, "qa-collector")["cases"]
    data = load_json(RESULTS, "qa-executor")
    errors = []
    results = data.get("results") if isinstance(data, dict) else None
    if not isinstance(results, list):
        fail(['results.json must be an object with a "results" list'])
    case_ids = [c["id"] for c in cases]
    seen = [r.get("id") for r in results if isinstance(r, dict)]
    for cid in case_ids:
        n = seen.count(cid)
        if n == 0:
            errors.append(f"{cid}: no result (a test case was lost)")
        elif n > 1:
            errors.append(f"{cid}: {n} results, expected exactly one")
    for rid in set(seen) - set(case_ids):
        errors.append(f"{rid}: result for an unknown test case")
    for r in results:
        if not isinstance(r, dict):
            errors.append("every result must be an object")
            continue
        rid, status = r.get("id"), r.get("status")
        if status not in STATUSES:
            errors.append(f"{rid}: status must be one of {sorted(STATUSES)}")
            continue
        checks = r.get("checks", [])
        if status in {"passed", "failed"}:
            if not isinstance(checks, list) or not checks:
                errors.append(f"{rid}: {status} needs a non-empty checks list")
            else:
                for i, c in enumerate(checks, 1):
                    if not (isinstance(c, dict) and text(c.get("expected")) and text(c.get("actual"))
                            and isinstance(c.get("ok"), bool)):
                        errors.append(f"{rid}: check {i} needs expected, actual (text) and ok (true/false)")
                oks = [c.get("ok") for c in checks if isinstance(c, dict)]
                if status == "passed" and not all(oks):
                    errors.append(f"{rid}: passed but a check has ok=false")
                if status == "failed" and all(oks):
                    errors.append(f"{rid}: failed but no check has ok=false")
        if status == "failed" and r.get("severity") not in SEVERITIES:
            errors.append(f"{rid}: failed needs severity high, normal or low")
        if status == "needs_human" and not text(r.get("question")):
            errors.append(f"{rid}: needs_human needs a question for the human")
        if status == "blocked" and not text(r.get("notes")):
            errors.append(f"{rid}: blocked needs notes (which step and what was seen)")
    if errors:
        fail(errors)
    return cases, results


def flagged_ids(results):
    return [r["id"] for r in results if r["status"] in FLAGGED]


def cmd_check(args):
    cases, results = check_run()
    if args.stage == "run":
        print(f"OK run: {len(results)} results for {len(cases)} cases")
        return
    flagged = flagged_ids(results)
    errors = []
    reviews = []
    if flagged:
        data = load_json(REVIEW, "qa-reviewer")
        reviews = data.get("reviews") if isinstance(data, dict) else None
        if not isinstance(reviews, list):
            fail(['review.json must be an object with a "reviews" list'])
    seen = [v.get("id") for v in reviews if isinstance(v, dict)]
    for fid in flagged:
        if seen.count(fid) != 1:
            errors.append(f"{fid}: flagged case needs exactly one review")
    for vid in set(seen) - set(flagged):
        errors.append(f"{vid}: reviewed but not flagged (the reviewer sees only flagged cases)")
    for v in reviews:
        vid, final = v.get("id"), v.get("final_status")
        if v.get("rerun") not in RERUN:
            errors.append(f"{vid}: rerun must be one of {sorted(RERUN)}")
        if final not in STATUSES:
            errors.append(f"{vid}: final_status must be one of {sorted(STATUSES)}")
        if not text(v.get("rationale")):
            errors.append(f"{vid}: rationale is required")
        if final == "failed":
            bug = v.get("bug_draft")
            if not (isinstance(bug, dict) and text(bug.get("title")) and isinstance(bug.get("steps"), list)
                    and bug.get("steps") and text(bug.get("expected")) and text(bug.get("actual"))
                    and bug.get("severity") in SEVERITIES):
                errors.append(f"{vid}: final failed needs bug_draft with title, steps, expected, actual, severity")
        if final == "needs_human" and not text(v.get("question")):
            errors.append(f"{vid}: final needs_human needs a question")
    if errors:
        fail(errors)
    print(f"OK final: {len(results)} results, {len(flagged)} flagged, {len(reviews)} reviewed")


def cmd_flagged(_):
    _, results = check_run()
    ids = flagged_ids(results)
    print(json.dumps({"flagged": ids}))


def cmd_report(_):
    cases, results = check_run()
    reviews = {}
    if REVIEW.exists():
        reviews = {v["id"]: v for v in load_json(REVIEW, "qa-reviewer").get("reviews", [])}
    by_id = {r["id"]: r for r in results}
    owner = {"passed": "-", "failed": "QA engineer → Developer", "blocked": "QA engineer",
             "needs_human": "QA lead / analyst"}
    rows, counts, bugs, notes = [], {s: 0 for s in STATUSES}, [], []
    for c in cases:
        r, v = by_id[c["id"]], reviews.get(c["id"])
        final = v["final_status"] if v else r["status"]
        counts[final] += 1
        if final == "failed":
            sev = (v.get("bug_draft") or {}).get("severity") if v else r.get("severity")
        else:
            sev = ""
        if v:
            why = v["rationale"]
            if final == "needs_human":
                why += " Question: " + v.get("question", "")
        elif r["status"] == "passed":
            why = "; ".join(ch["actual"] for ch in r["checks"])
        elif r["status"] == "failed":
            why = "; ".join(f"expected {ch['expected']} actual {ch['actual']}"
                            for ch in r["checks"] if not ch["ok"])
        else:
            why = r.get("question") or r.get("notes") or ""
        rows.append((c["id"], c["title"], final, sev or "", owner[final], why))
        if v and v.get("bug_draft") and final == "failed":
            bugs.append((c["id"], v["bug_draft"]))
        if text(r.get("notes")) and "injection" in r["notes"].lower():
            notes.append((c["id"], r["notes"]))
    e = html.escape
    table = "".join(
        f"<tr class='{s}'><td>{e(i)}</td><td>{e(t)}</td><td><b>{e(s)}</b></td><td>{e(sv)}</td>"
        f"<td>{e(o)}</td><td>{e(w)}</td></tr>" for i, t, s, sv, o, w in rows)
    bug_html = "".join(
        f"<div class='bug'><h3>{e(i)}: {e(b['title'])}</h3><p>Severity: {e(b['severity'])}</p><ol>"
        + "".join(f"<li>{e(s)}</li>" for s in b["steps"])
        + f"</ol><p>Expected: {e(b['expected'])}</p><p>Actual: {e(b['actual'])}</p></div>"
        for i, b in bugs) or "<p>No bug drafts.</p>"
    note_html = "".join(f"<li>{e(i)}: {e(n)}</li>" for i, n in notes) or "<li>None.</li>"
    summary = ", ".join(f"{k}: {counts[k]}" for k in ("passed", "failed", "needs_human", "blocked"))
    REPORT.write_text(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<title>Demo Shop QA report</title><style>
body{{font-family:-apple-system,Segoe UI,Arial,sans-serif;margin:32px;color:#1d2330}}
table{{border-collapse:collapse;width:100%}}td:first-child{{white-space:nowrap}}td,th{{border-bottom:1px solid #ddd;padding:8px;text-align:left;vertical-align:top}}
tr.failed td:nth-child(3){{color:#b00020}}tr.needs_human td:nth-child(3){{color:#9a6200}}tr.passed td:nth-child(3){{color:#1b7a35}}
.bug{{border-left:3px solid #b00020;padding:4px 16px;margin:12px 0;background:#fdf6f6}}
</style></head><body>
<h1>Demo Shop QA report</h1>
<p>Built {datetime.now().strftime('%Y-%m-%d %H:%M')} from runtime/results.json and runtime/review.json. {e(summary)}.</p>
<p>Agents prepared these decisions. A human QA engineer checks them and files bugs.</p>
<table><tr><th>ID</th><th>Test case</th><th>Status</th><th>Severity</th><th>Who acts next</th><th>Why</th></tr>{table}</table>
<h2>Bug drafts (not filed)</h2>{bug_html}
<h2>Notes</h2><ul>{note_html}</ul>
</body></html>""", encoding="utf-8")
    print(f"Report: {REPORT.relative_to(ROOT)} ({summary})")


def main():
    parser = argparse.ArgumentParser(description="Demo Shop QA tool")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("collect")
    check = sub.add_parser("check")
    check.add_argument("--stage", choices=["run", "final"], required=True)
    sub.add_parser("flagged")
    sub.add_parser("report")
    args = parser.parse_args()
    {"collect": cmd_collect, "check": cmd_check, "flagged": cmd_flagged, "report": cmd_report}[args.cmd](args)


if __name__ == "__main__":
    main()
