from fastapi import FastAPI, UploadFile, File
from app.ocr.trocr import extract_text
from app.evaluation.rubric import evaluate_with_rubric
from app.feedback.generator import generate_feedback
from app.utils.warnings import check_warnings
from app.schemas.response import build_response

app = FastAPI()

RUBRIC = [
    {"concept": "Definition of photosynthesis", "marks": 2},
    {"concept": "Conversion of light energy", "marks": 2},
    {"concept": "Outcome or example", "marks": 1}
]

EXPECTED = """
Photosynthesis is the process by which green plants use sunlight
to make food using chlorophyll.
"""

@app.post("/evaluate")
async def evaluate_answer(file: UploadFile = File(...)):
    image_bytes = await file.read()

    text, confidence = extract_text(image_bytes)
    marks, breakdown = evaluate_with_rubric(text, RUBRIC)
    feedback = generate_feedback(text, EXPECTED)
    warning = check_warnings(confidence)

    return build_response(
        text, confidence, marks, breakdown, feedback, warning
    )

# 🔽 ADD THIS AT THE BOTTOM 🔽
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
