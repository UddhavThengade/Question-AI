
from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_text(text):
    if not text or not text.strip():
        raise ValueError("No readable text found in the uploaded document.")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    chunks = splitter.split_text(text)

    return chunks
