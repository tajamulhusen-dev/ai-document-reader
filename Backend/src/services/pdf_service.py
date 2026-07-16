import os
import uuid
import fitz
from werkzeug.datastructures import FileStorage


class PDFService:
    ALLOWED_EXTENSIONS = {"pdf"}

    @staticmethod
    def is_valid_file(file: FileStorage) -> bool:
        if not file:
            return False

        if file.filename == "":
            return False

        extension = file.filename.rsplit(".", 1)[-1].lower()
        return extension in PDFService.ALLOWED_EXTENSIONS

    @staticmethod
    def save_file(file: FileStorage, upload_folder: str) -> tuple[str, str]:
        extension = file.filename.rsplit(".", 1)[-1].lower()
        filename = f"{uuid.uuid4()}.{extension}"
        filepath = os.path.join(upload_folder, filename)
        file.save(filepath)
        return filename, filepath

    @staticmethod
    def extract_text(filepath: str) -> tuple[str, int]:
        document = fitz.open(filepath)
        pages = document.page_count
        text = ""

        for page in document:
            text += page.get_text()

        document.close()
        return text.strip(), pages

    @staticmethod
    def process_upload(file: FileStorage, upload_folder: str):
        if not PDFService.is_valid_file(file):
            raise ValueError("Only PDF files are allowed.")

        filename, filepath = PDFService.save_file(file, upload_folder)

        try:
            text, pages = PDFService.extract_text(filepath)
            if not text:
                raise ValueError("No readable text found. The PDF may be scanned.")

            return {
                "filename": filename,
                "filepath": filepath,
                "pages": pages,
                "text": text,
            }
        except Exception:
            if os.path.exists(filepath):
                os.remove(filepath)
            raise
