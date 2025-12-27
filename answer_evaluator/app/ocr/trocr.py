import pytesseract
import cv2
import numpy as np
from PIL import Image
import io
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)

def extract_text(image_bytes):
    # Convert bytes → image
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

    # Convert to OpenCV format
    open_cv_image = np.array(image)
    gray = cv2.cvtColor(open_cv_image, cv2.COLOR_BGR2GRAY)

    # Improve contrast
    gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]

    # OCR
    text = pytesseract.image_to_string(
        gray,
        lang="eng",
        config="--psm 6"
    ).strip()

    if not text:
        return "", 0.0

    confidence = 0.75 if len(text) > 40 else 0.6
    return text, confidence
