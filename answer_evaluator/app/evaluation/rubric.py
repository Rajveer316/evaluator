from app.evaluation.similarity import get_similarity

def evaluate_with_rubric(student_answer, rubric):
    total_marks = 0
    details = []

    for item in rubric:
        similarity = get_similarity(student_answer, item["concept"])

        if similarity > 0.7:
            awarded = item["marks"]
        elif similarity > 0.4:
            awarded = item["marks"] * similarity
        else:
            awarded = 0

        details.append({
            "concept": item["concept"],
            "similarity": round(similarity, 2),
            "marks_awarded": round(awarded, 2)
        })

        total_marks += awarded

    return round(total_marks, 2), details
