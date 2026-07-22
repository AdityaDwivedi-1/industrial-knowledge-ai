from pathlib import Path

import easyocr


class EasyOCREngine:
    """
    OCR engine for extracting text from images.
    """

    def __init__(self):
        # Initialize only once
        self.reader = easyocr.Reader(
            ["en"],
            gpu=False
        )

    def extract_text(self, image_path: str | Path) -> str:
        """
        Extract text from an image.

        Args:
            image_path: Path to image file

        Returns:
            Extracted text
        """

        image_path = str(image_path)

        results = self.reader.readtext(
            image_path,
            detail=0,
            paragraph=True,
        )

        return "\n".join(results).strip()