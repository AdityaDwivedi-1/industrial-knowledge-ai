"""
Universal document parser for INDUS MIND.

Supported formats:
- PDF
- DOCX
- XLSX
- Images (PNG, JPG, JPEG)

Returns a ParsedDocument object.
"""

from pathlib import Path
from datetime import datetime

import fitz  # PyMuPDF
import pandas as pd
from docx import Document
from PIL import Image

from ai.schemas.document import (
    ParsedDocument,
    DocumentMetadata,
    DocumentPage,
)


class DocumentParser:

    SUPPORTED_EXTENSIONS = {
        ".pdf",
        ".docx",
        ".xlsx",
        ".png",
        ".jpg",
        ".jpeg",
    }

    def parse(self, file_path: str | Path) -> ParsedDocument:

        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError(file_path)

        extension = file_path.suffix.lower()

        if extension not in self.SUPPORTED_EXTENSIONS:
            raise ValueError(f"Unsupported file type: {extension}")

        metadata = self._build_metadata(file_path)

        if extension == ".pdf":
            pages = self._parse_pdf(file_path)

        elif extension == ".docx":
            pages = self._parse_docx(file_path)

        elif extension == ".xlsx":
            pages = self._parse_excel(file_path)

        else:
            pages = self._parse_image(file_path)

        return ParsedDocument(
            metadata=metadata,
            pages=pages,
        )

    # --------------------------------------------------------

    def _build_metadata(self, file_path: Path) -> DocumentMetadata:

        stat = file_path.stat()

        return DocumentMetadata(
            filename=file_path.name,
            file_type=file_path.suffix.lower().replace(".", ""),
            file_size=stat.st_size,
            created_at=datetime.fromtimestamp(stat.st_ctime),
            modified_at=datetime.fromtimestamp(stat.st_mtime),
        )

    # --------------------------------------------------------

    def _parse_pdf(self, file_path: Path):

        document = fitz.open(file_path)

        pages = []

        for page_number, page in enumerate(document, start=1):

            text = page.get_text()

            pages.append(
                DocumentPage(
                    page_number=page_number,
                    text=text.strip(),
                )
            )

        return pages

    # --------------------------------------------------------

    def _parse_docx(self, file_path: Path):

        doc = Document(file_path)

        text = "\n".join(
            paragraph.text
            for paragraph in doc.paragraphs
            if paragraph.text.strip()
        )

        return [
            DocumentPage(
                page_number=1,
                text=text,
            )
        ]

    # --------------------------------------------------------

    def _parse_excel(self, file_path: Path):

        workbook = pd.read_excel(file_path, sheet_name=None)

        pages = []

        for index, (sheet_name, dataframe) in enumerate(workbook.items(), start=1):

            text = dataframe.to_string(index=False)

            pages.append(
                DocumentPage(
                    page_number=index,
                    text=f"Sheet: {sheet_name}\n\n{text}",
                )
            )

        return pages

    # --------------------------------------------------------

    def _parse_image(self, file_path: Path):

        # OCR will be added in the next step.

        Image.open(file_path)

        return [
            DocumentPage(
                page_number=1,
                text="",
            )
        ]