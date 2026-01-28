from app.core.questions import QUESTIONS

def generate_test(weak_concepts, limit=3):
    selected = []

    for q in QUESTIONS:
        if any(c in q["concepts"] for c in weak_concepts):
            selected.append(q)

    return selected[:limit]
