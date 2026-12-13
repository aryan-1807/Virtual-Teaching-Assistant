import easyocr
import numpy as np
from PIL import Image

try:
    import streamlit as st

    @st.cache_resource(show_spinner=False)
    def _get_ocr_reader():
        return easyocr.Reader(['en'], gpu=False)
except Exception:
    _cached_reader = None

    def _get_ocr_reader():
        global _cached_reader
        if _cached_reader is None:
            _cached_reader = easyocr.Reader(['en'], gpu=False)
        return _cached_reader


def extract_image_text(image_file):
    try:
        # Convert uploaded file to OpenCV/Numpy format
        image = Image.open(image_file)
        img_np = np.array(image)

        reader = _get_ocr_reader()

        results = reader.readtext(img_np)
        extracted_text = " ".join([res[1] for res in results])
        
        return extracted_text if extracted_text.strip() else "Error: No text detected in image."
    except Exception as e:
        return f"Error processing image text: {str(e)}"