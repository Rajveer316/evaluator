from fastapi import FastAPI, UploadFile, File
from app.ocr.trocr import extract_text
from app.evaluation.rubric import evaluate_with_rubric
from app.feedback.generator import generate_feedback
from app.utils.warnings import check_warnings
from app.schemas.response import build_response

app = FastAPI(
    title="AI Answer Evaluator (MVP)",
    description="Evaluates handwritten answers using OCR + semantic checking",
    version="0.1"
)

# -------------------------------
# TEACHER-DEFINED DATA (MVP)
# -------------------------------

RUBRIC = [
    {"concept": "Definition of photosynthesis", "marks": 2},
    {"concept": "Conversion of light energy", "marks": 2},
    {"concept": "Outcome or example", "marks": 1}
]

EXPECTED_ANSWER = """
Photosynthesis is the process by which green plants use sunlight
to make food using chlorophyll.
"""

# -------------------------------
# ROOT ROUTE (Health Check)
# -------------------------------

@app.get("/")
def root():
    return {
        "status": "AI Answer Evaluator API is running",
        "message": "Go to /docs to test the /evaluate endpoint"
    }

# -------------------------------
# MAIN EVALUATION ENDPOINT
# -------------------------------

@app.post("/evaluate")
async def evaluate_answer(file: UploadFile = File(...)):
    # 1️⃣ Read uploaded image
    image_bytes = await file.read()

    # 2️⃣ OCR: handwriting → text
    text, confidence = extract_text(image_bytes)

    # 3️⃣ If OCR fails, stop safely
    if not text:
        return {
            "error": "OCR failed or model is loading. Please try again.",
            "ocr_confidence": confidence,
            "warning": "Handwriting could not be read reliably. Human review required."
        }

    # 4️⃣ Evaluate using rubric (semantic, not exact match)
    marks, breakdown = evaluate_with_rubric(text, RUBRIC)

    # 5️⃣ Generate feedback & correct explanation
    feedback = generate_feedback(text, EXPECTED_ANSWER)

    # 6️⃣ Check if human review is needed
    warning = check_warnings(confidence)

    # 7️⃣ Build final response
    return build_response(
        extracted_text=text,
        confidence=confidence,
        marks=marks,
        breakdown=breakdown,
        feedback=feedback,
        warning=warning
    )


# -------------------------------
# LOCAL RUN SUPPORT
# -------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
