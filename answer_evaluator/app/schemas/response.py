def build_response(text, confidence, marks, breakdown, feedback, warning):
    return {
        "extracted_text": text,
        "ocr_confidence": confidence,
        "marks_awarded": marks,
        "evaluation_breakdown": breakdown,
        "feedback": feedback,
        "warning": warning
    }
