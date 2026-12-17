import csv
import shutil
from pathlib import Path
from task2_model import respond, terms
from report import render

ROOT = Path(__file__).resolve().parent
DATA, OUT = ROOT / "data", ROOT / "output"


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def save(name, rows):
    with (OUT / name).open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def evaluate():
    OUT.mkdir(exist_ok=True)
    working = OUT / "practice-working.csv"
    shutil.copyfile(DATA / "practice-data.csv", working)
    rows = read(working)
    fields = ("case_id", "intent", "question", "reference_answer", "expected_action")
    for i, row in enumerate(rows, 2):
        if any(not (row.get(k) or "").strip() for k in fields):
            raise ValueError(f"Missing practice field at line {i}")
    refs = {r["case_id"]: r for r in rows}
    kb = read(DATA / "knowledge-base.csv")
    covered = []
    for doc in kb:
        ids = doc["all_case_ids"].split(" | ")
        if doc["case_id"] not in ids:
            raise ValueError("Representative ID missing")
        for key in ids:
            if key not in refs or any(doc[k] != refs[key][k] for k in fields[1:]):
                raise ValueError(f"Inconsistent source {key}")
        covered.extend(ids)
    if not rows or len(refs) != len(rows) or sorted(covered) != sorted(refs):
        raise ValueError("Inconsistent case coverage")
    print(f"Checked {len(rows)} synthetic records against {len(kb)} Task 2 groups")

    def expected(key):
        if key == "-":
            return "abstain", "No verified answer is available.", "-"
        r = refs[key]
        return r["expected_action"], r["reference_answer"], key

    tests = read(DATA / "synthetic-holdout.csv")
    seen = {r["question"].strip().casefold() for r in rows}
    vocab = {frozenset(terms(r["question"])) for r in rows}
    table = []
    for t in tests:
        q = t["question"].strip()
        if not q or q.casefold() in seen:
            raise ValueError(f"Empty or repeated holdout: {q}")
        seen.add(q.casefold())
        # Send only the question and frozen reference records to the assistant.
        act, reply, source, score = respond(q, kb)
        a, text, ref = expected(t["reference_id"])
        ok = (act, reply, source) == (a, text, ref)
        table.append(dict(test_id=t["test_id"], group=t["group"], question=q,
                          expected_action=a, observed_action=act, correct=int(ok),
                          expected_source=ref, observed_source=source,
                          expected_response=text, observed_response=reply,
                          similarity=round(score, 4),
                          familiar_terms=frozenset(terms(q)) in vocab))
    save("evaluation-table.csv", table)
    summary = []
    for group in ["Overall", "Reset", "Invoice", "Unknown"]:
        part = [r for r in table if group == "Overall" or r["group"] == group]
        hits = sum(r["correct"] for r in part)
        rate = f"{hits/len(part):.1%}"
        print(f"{group:<10} {hits}/{len(part)} correct ({rate})")
        summary.append(dict(group=group, correct=hits, total=len(part), accuracy=rate))
    save("summary.csv", summary)

    # Separate checks from the supplied template do not count toward the score.
    validation = read(DATA / "validation-template.csv")
    checks = {"T01": (refs["CASE-0001"]["question"], expected("CASE-0001")),
              "T02": ("", ("clarify", "Please enter a question.", "-")),
              "T03": (refs["CASE-0003"]["question"], expected("CASE-0003"))}
    log = ["Synthetic validation cases | separate from held-out scoring"]
    for t in validation:
        key = t["test_id"]
        q, target = checks[key]
        got = respond(q, kb)[:3]
        status = "PASS" if got == target else "FAIL"
        t.update(expected=" | ".join(target), observed=" | ".join(got),
                 pass_fail=status, evidence=f"test-log.txt [{key}]")
        log.extend(["", f"[{key}] {status}  {q!r}", "Expected = "+t["expected"],
                    "Observed = "+t["observed"]])
        print(key, t["test_case"], status)
    save("validation-results.csv", validation)
    (OUT / "test-log.txt").write_text("\n".join(log)+"\n", encoding="utf-8")
    render(OUT, table, summary)
    print("Open output/evaluation-report.html in your browser.")
    if any(t["pass_fail"] != "PASS" for t in validation):
        raise SystemExit(1)


if __name__ == "__main__":
    evaluate()
