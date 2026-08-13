# ocr/preprocess.py

import cv2
import numpy as np

def preprocess_image(image_bytes):
    """
    Performs image preprocessing using OpenCV:
    1. Grayscale
    2. Resize/Scale up for better OCR
    3. Denoising
    4. Contrast enhancement (CLAHE)
    5. Adaptive thresholding
    6. Sharpening
    Returns a dictionary of stages (original, grayscale, preprocessed)
    """
    # Convert bytes to numpy array
    nparr = np.frombuffer(image_bytes, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    if img is None:
        raise ValueError("Could not decode image.")

    # 1. Grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # 2. Resize (upscale by 2x for better text/number resolution)
    resized = cv2.resize(gray, (0, 0), fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)
    
    # 3. Denoising
    denoised = cv2.fastNlMeansDenoising(resized, h=10, templateWindowSize=7, searchWindowSize=21)
    
    # 4. Contrast enhancement (CLAHE)
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    contrast = clahe.apply(denoised)
    
    # 5. Adaptive thresholding
    thresh = cv2.adaptiveThreshold(
        contrast, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, 
        cv2.THRESH_BINARY, 11, 2
    )
    
    # 6. Sharpening
    kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
    sharpened = cv2.filter2D(thresh, -1, kernel)

    # Encode to bytes for displaying in Streamlit
    _, encoded_orig = cv2.imencode('.jpg', img)
    _, encoded_gray = cv2.imencode('.jpg', gray)
    _, encoded_prep = cv2.imencode('.jpg', sharpened)

    return {
        "original": encoded_orig.tobytes(),
        "grayscale": encoded_gray.tobytes(),
        "preprocessed": encoded_prep.tobytes(),
        "processed_cv2_image": sharpened
    }
