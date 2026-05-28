from __future__ import annotations

import json
import re
from pathlib import Path

import pypdfium2 as pdfium
import pytesseract
from PIL import Image, ImageOps


def preprocess_image(image: Image.Image) -> Image.Image:
    """Apply basic computer-vision preprocessing to improve OCR accuracy."""
    gray = ImageOps.grayscale(image)
    gray = ImageOps.autocontrast(gray)
    width, height = gray.size
    if width < 1200 or height < 1200:
        scale = 2
        gray = gray.resize((width * scale, height * scale), Image.Resampling.LANCZOS)
    return gray.point(lambda p: 255 if p > 180 else 0, mode="1")


def _open_images(path: str) -> list[Image.Image]:
    file_path = Path(path)
    if file_path.suffix.lower() == ".pdf":
        pdf = pdfium.PdfDocument(str(file_path))
        pages = []
        for page in pdf:
            bitmap = page.render(scale=2.0)
            image = bitmap.to_pil()
            pages.append(image.convert("RGB"))
        return pages

    image = Image.open(file_path).convert("RGB")
    return [image]


def extract_text(path: str) -> str:
    """Extract plain text from a PDF or image file using OCR."""
    text_parts = []
    for image in _open_images(path):
        text_parts.append(pytesseract.image_to_string(preprocess_image(image)).strip())
    return "\n\n".join(part for part in text_parts if part)


def extract_profile(text: str) -> dict[str, object]:
    """Extract lightweight profile data from OCR text."""
    email = re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    phone = re.search(r"(?:\+?\d[\-\s]?)?(?:\(?\d{2,4}\)?[\-\s]?){2,3}\d{3,4}", text)
    skills = sorted(set(re.findall(r"\b(Python|JavaScript|SQL|Docker|Git|Linux|React|FastAPI|Django|AI|ML|Pandas|TensorFlow|PyTorch)\b", text, flags=re.IGNORECASE)))

    summary = []
    if email:
        summary.append("Email found")
    if phone:
        summary.append("Phone found")
    if skills:
        summary.append("Skill keywords found")

    return {
        "email": email.group(0) if email else None,
        "phone": phone.group(0).strip() if phone else None,
        "skills": skills,
        "summary": "; ".join(summary) or "No obvious contact details found",
        "word_count": len(re.findall(r"\b\w+\b", text)),
    }


def build_output(path: str) -> dict[str, object]:
    """Build a JSON-ready result object from a CV file."""
    text = extract_text(path)
    profile = extract_profile(text)
    return {
        "source": str(Path(path)),
        "text": text,
        "profile": profile,
    }


def save_json(path: str, payload: dict[str, object]) -> str:
    """Write a result object to JSON on disk."""
    output_path = Path(path)
    output_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return str(output_path)
