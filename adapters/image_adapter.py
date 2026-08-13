# adapters/image_adapter.py

from ocr.extractor import extract_vitals_from_image

def parse_image_vitals(image_bytes):
    """
    Standardizes OCR extraction output.
    Returns:
        dict: containing parameters, extracted, confidence, and editable values.
        bool: status of tesseract availability.
    """
    extracted_vitals, tesseract_available = extract_vitals_from_image(image_bytes)
    return extracted_vitals, tesseract_available
