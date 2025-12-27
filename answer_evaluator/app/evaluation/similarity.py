import requests
from app.config import HEADERS

SIM_API = (
    "https://router.huggingface.co/hf-inference/models/"
    "sentence-transformers/all-MiniLM-L6-v2"
)

def get_similarity(student, concept):
    payload = {
        "inputs": {
            "source_sentence": student,
            "sentences": [concept]
        }
    }

    response = requests.post(
        SIM_API,
        headers=HEADERS,
        json=payload,
        timeout=60
    )

    # API-level failure
    if response.status_code != 200:
        print("Similarity API error:", response.text)
        return 0.0

    # Empty response
    if not response.text.strip():
        print("Similarity API empty response")
        return 0.0

    try:
        result = response.json()
    except Exception:
        print("Similarity JSON decode failed:", response.text)
        return 0.0

    # HF error object
    if isinstance(result, dict) and "error" in result:
        print("Similarity model error:", result["error"])
        return 0.0

    # Expected: list of floats
    if isinstance(result, list) and len(result) > 0:
        return float(result[0])

    return 0.0
