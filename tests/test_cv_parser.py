from PIL import Image

from cv_ocr_project.ocr import extract_profile, preprocess_image


def test_preprocess_image_returns_binary_image():
    image = Image.new("RGB", (200, 100), color="white")

    result = preprocess_image(image)

    assert result.mode == "1"


def test_extract_profile_extracts_resume_details():
    text = """
    Jane Doe
    Senior Python Engineer
    jane@example.com
    +1 555 123 4567
    Skills: Python, SQL, Docker, Git
    """

    profile = extract_profile(text)

    assert profile["email"] == "jane@example.com"
    assert profile["phone"] == "+1 555 123 4567"
    assert "Python" in profile["skills"]
    assert "Docker" in profile["skills"]
