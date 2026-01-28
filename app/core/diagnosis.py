def diagnose(payload: dict):
    """
    Simple diagnostic AI:
    - Looks at answers
    - Marks wrong answers
    - Maps them to weak concepts
    """

    answers = payload.get("answers", [])
    mastery = payload.get("mastery", {})

    weak_concepts = []

    # Simple hardcoded mapping for demo
    concept_map = {
        "Q1": "Friction",
        "Q2": "Vectors"
    }

    for ans in answers:
        qid = ans.get("question_id")
        selected = ans.get("selected")

        # For demo: assume correct answers
        correct_answers = {
            "Q1": "B",
            "Q2": "B"
        }

        if qid in correct_answers and selected != correct_answers[qid]:
            weak_concepts.append(concept_map.get(qid, "Unknown"))

    # Update mastery scores
    for concept in weak_concepts:
        mastery[concept] = mastery.get(concept, 1.0) - 0.3

    return {
        "updated_mastery": mastery,
        "weak_concepts": list(set(weak_concepts))
    }
