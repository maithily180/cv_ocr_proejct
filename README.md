# CVVision OCR

[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Portfolio Project](https://img.shields.io/badge/Project-Computer%20Vision-orange.svg)](https://github.com)

CVVision OCR is a compact computer vision and document-analysis project designed to turn CVs, resumes, and scanned documents into searchable text and structured profile data.

## Overview

This project demonstrates a practical document-understanding pipeline for computer vision applications: image ingestion, preprocessing, OCR, and structured extraction. It is built as a clean, Git-friendly portfolio project that highlights skills relevant to resume parsing, archive search, and document intelligence workflows.

### At a glance

- OCR + image preprocessing pipeline
- PDF and image input support
- Structured JSON extraction for downstream automation
- Suitable for a computer vision / document intelligence portfolio

## Why this project stands out

- Uses image preprocessing and OCR as a real document-understanding pipeline
- Handles PDF and image inputs, which is common in real-world CV/document workflows
- Produces structured JSON outputs suitable for automation, search, and downstream analytics
- Demonstrates practical skills in image processing, OCR, and text extraction for a computer vision portfolio

## Pipeline

1. Input ingestion: load a PDF or image file
2. Image conversion: render PDF pages into RGB images
3. Preprocessing: apply grayscale, contrast enhancement, and thresholding to improve OCR robustness
4. OCR stage: extract text from the processed image
5. Structured extraction: identify email, phone, and skill-related terms
6. Output: save a JSON result for downstream search, analytics, or ATS integration

## Technical highlights

| Area | Focus |
| --- | --- |
| Computer Vision | Image preprocessing for better OCR robustness |
| OCR | Text extraction from scanned documents and CVs |
| Data Output | Structured JSON for automation and search |
| Portfolio Value | Clean, extendable starter project for interviews |

- Document OCR pipeline with image preprocessing
- Lightweight Python implementation for rapid prototyping
- JSON output for automation and integration
- Portfolio-ready structure for GitHub and interviews

## Features

- PDF + image ingestion
- OCR-based text extraction
- Basic image preprocessing for better recognition
- Structured profile extraction (email, phone, skills, word count)
- JSON output for easy integration into ATS, search, or analytics tools

## Quick start

```bash
python -m pip install -e .
visioncv path/to/cv.pdf --output results.json
```

### Example output

```json
{
  "source": "sample_cv.pdf",
  "profile": {
    "email": "jane@example.com",
    "skills": ["Python", "Docker", "SQL"]
  }
}
```

## Example

```bash
visioncv sample_cv.pdf --output cv_summary.json
```

## Job-application angle

This project is intentionally lightweight, clean, and Git-friendly, making it suitable as a portfolio starter for roles in computer vision, document intelligence, OCR systems, and applied AI. It shows that I can build small but meaningful vision-driven applications that combine image processing, text extraction, and structured output.

### Future improvements

- Add layout analysis and region detection
- Integrate stronger OCR / vision models
- Support named-entity extraction for experience and education
- Build a small web UI for document upload and visualization

## Example use cases

- Resume parsing and candidate profile extraction
- Searchable document archives
- OCR pipelines for scanned forms and invoices
- Computer vision prototypes for document intelligence
