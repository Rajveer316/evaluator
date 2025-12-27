import requests
from app.config import HEADERS

LLM_API = (
    "https://router.huggingface.co/hf-inference/models/"
    "google/flan-t5-base"
)

def generate_feedback(student, expected):
    prompt = f"""
Compare the student's answer with the expected answer.
List missing points and give the correct explanation briefly.

Student Answer:
{student}

Expected Answer:
{expected}
"""

    response = requests.post(
        LLM_API,
        headers=HEADERS,
        json={"inputs": prompt},
        timeout=60
    )

    # API failure
    if response.status_code != 200:
        print("Feedback API error:", response.text)
        return "Feedback could not be generated at this time."

    if not response.text.strip():
        return "Feedback model returned no response."

    try:
        result = response.json()
    except Exception:
        print("Feedback JSON decode failed:", response.text)
        return "Feedback could not be generated."

    # HF error format
    if isinstance(result, dict) and "error" in result:
        print("Feedback model error:", result["error"])
        return "Feedback model is loading or unavailable."

    # Expected HF output: list of dicts
    if isinstance(result, list) and len(result) > 0:
        return result[0].get("generated_text", "No feedback generated.")

    return "No feedback generated."
