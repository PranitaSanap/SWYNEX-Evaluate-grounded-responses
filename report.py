from html import escape as esc


def render(out, rows, summary):
    cards = "".join(f'<section>{r["group"]}<strong>{r["accuracy"]}</strong>'
                    f'{r["correct"]} of {r["total"]} correct</section>' for r in summary)
    entries = []
    for r in rows:
        detail = "".join(f'<p><b>{label}</b> {esc(r[k+"_response"])} '
                         f'({esc(r[k+"_source"])})</p>'
                         for label, k in [("Expected", "expected"), ("Observed", "observed")])
        verdict = "Correct" if r["correct"] else "Miss"
        entries.append(f"""<tr class="{verdict}"><td>{esc(r['test_id'])}</td>
<td><details><summary>{esc(r['question'])}</summary>{detail}</details></td>
<td>{esc(r['expected_action'])}</td><td>{esc(r['observed_action'])}</td>
<td><b>{verdict}</b></td></tr>""")
    page = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Grounded responses | SWYNEX Task 3</title>
<style>
body{margin:4% auto;width:92%;max-width:1100px;background:#f4f7fa;color:#152e48;font:16px/1.5 system-ui}
header{color:#075f63;font-weight:700;letter-spacing:.1em;font-size:13px}
h1{font-size:clamp(28px,4vw,42px);margin:8px 0}article{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:12px}
section{background:white;border-top:4px solid #17847d;padding:16px;border-radius:8px}
section:first-child{color:white;background:#103a54}strong{font-size:32px;display:block}
div{overflow:auto}table{background:white;border-collapse:collapse;width:100%;font-size:15px}
td,th{text-align:left;padding:11px;border-bottom:1px solid #dfe6eb;vertical-align:top}
th{background:#183951;color:white}summary{cursor:pointer}.Miss{background:#fff2e2;color:#803508}
.Correct td:last-child{color:#05665e}a{color:#075f63}details p{font-size:14px;max-width:420px}
</style><header>SWYNEX / AI INTERNSHIP &nbsp; • &nbsp; TASK 03</header>
<h1>Grounded response evaluation</h1>
<p>Held-out synthetic questions scored against the Task 2 assistant. Each correct result requires the expected action, response and source.</p>
<article>""" + cards + """</article>
<h2>Question review</h2><p>Select a question to compare the responses and source IDs. A dash means no source was cited.</p>
<div><table><thead><tr><th>ID</th><th>Question</th><th>Expected action</th><th>Observed action</th><th>Result</th></tr></thead>
<tbody>""" + "".join(entries) + """</tbody></table></div>
<p><a href="evaluation-table.csv">Evaluation CSV</a> · <a href="test-log.txt">Separate validation log</a></p></html>"""
    (out / "evaluation-report.html").write_text(page, encoding="utf-8")
