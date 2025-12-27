def check_warnings(confidence):
    if confidence < 0.6:
        return "Handwriting unclear. Human review recommended."
    return None
