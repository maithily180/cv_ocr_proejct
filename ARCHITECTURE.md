# Architecture Overview

CVVision OCR follows a simple document-understanding pipeline:

1. Input Layer
   - Accepts PDF files and image files.

2. Vision Preprocessing
   - Converts pages to RGB images.
   - Applies grayscale, contrast enhancement, and thresholding to improve OCR robustness.

3. OCR Stage
   - Uses Tesseract to extract text from processed images.

4. Structured Extraction
   - Detects candidate contact details and skill keywords.

5. Output Layer
   - Writes a JSON file that can be consumed by search, analytics, or ATS tooling.

This architecture is intentionally compact and easy to extend with better OCR models, layout analysis, or classification layers.
