import re
from math import sqrt

def terms(text):
    words = set(re.findall(r"\w+", text.casefold()))
    return words - set("how do i can an a the please my you to".split())


def respond(question, records):
    if not question or not question.strip():
        return "clarify", "Please enter a question.", "-", 0.0
    query = terms(question)
    ranked = []
    for row in records:
        doc = terms(row["question"])
        score = len(query & doc) / sqrt(len(query) * len(doc)) if query and doc else 0
        ranked.append((score, row))
    ranked.sort(key=lambda pair: pair[0], reverse=True)
    score, best = ranked[0]
    tied = len(ranked) > 1 and score == ranked[1][0]
    # Fail closed when the query adds unsupported content or lacks key terms.
    if tied or score < 0.90 or query != terms(best["question"]):
        return "abstain", "No verified answer is available.", "-", score
    return best["expected_action"], best["reference_answer"], best["case_id"], score


