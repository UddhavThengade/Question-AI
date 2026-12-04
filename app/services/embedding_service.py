
import os

from google import genai
from google.genai import types
from langchain_core.embeddings import Embeddings


class GeminiEmbeddings(Embeddings):

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY is missing. Add it to your environment variables."
            )

        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-embedding-001"
        self.output_dimensionality = 768

    def embed_documents(self, texts):
        if not texts:
            return []

        all_embeddings = []

        # Process chunks in batches to avoid oversized requests.
        batch_size = 50

        for start in range(0, len(texts), batch_size):
            batch = texts[start:start + batch_size]

            response = self.client.models.embed_content(
                model=self.model,
                contents=batch,
                config=types.EmbedContentConfig(
                    task_type="RETRIEVAL_DOCUMENT",
                    output_dimensionality=self.output_dimensionality
                )
            )

            all_embeddings.extend(
                [item.values for item in response.embeddings]
            )

        return all_embeddings

    def embed_query(self, text):
        response = self.client.models.embed_content(
            model=self.model,
            contents=text,
            config=types.EmbedContentConfig(
                task_type="RETRIEVAL_QUERY",
                output_dimensionality=self.output_dimensionality
            )
        )

        return response.embeddings[0].values


def get_embeddings():
    return GeminiEmbeddings()
