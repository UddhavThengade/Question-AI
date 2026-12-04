
import pymupdf
from docx import Document
from io import BytesIO


def extract_text(file, filename):
    extension = filename.rsplit(".", 1)[-1].lower()

    if extension == "pdf":
        pdf_bytes = file.read()

        pdf_document = pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        text = "\n".join(
            page.get_text() for page in pdf_document
        )

        pdf_document.close()
        return text

    elif extension == "docx":
        document = Document(BytesIO(file.read()))

        return "\n".join(
            paragraph.text for paragraph in document.paragraphs
        )

    elif extension == "txt":
        return file.read().decode("utf-8", errors="ignore")

    else:
        raise ValueError("Unsupported file format")
