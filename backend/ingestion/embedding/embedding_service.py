from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings

from backend.core.config import settings


class EmbeddingService:

    def __init__(self):
        self._model = HuggingFaceEmbeddings(
            model_name=settings.EMBEDDING_MODEL,
            model_kwargs={
                "device": "cpu",
            },
            encode_kwargs={
                "normalize_embeddings": True,
            },
        )

    async def embed_documents(
        self,
        documents: list[Document],
    ) -> list[list[float]]:
        """
        Generate embeddings for document chunks.
        """

        texts = [
            document.page_content
            for document in documents
        ]

        return await self._model.aembed_documents(texts)

    async def embed_query(
        self,
        query: str,
    ) -> list[float]:
        """
        Generate embedding for a user query.
        """

        return await self._model.aembed_query(query)