from backend.core.config import settings
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

class RecursiveSplitter():

    def __init__(
        self,
        chunk_size: int = settings.SPLIT_CHUNK_SIZE,
        chunk_overlap: int = settings.SPLIT_CHUNK_OVERLAP
    ):
        self._splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                "",
            ],
        )

    def split(
        self,
        documents: list[Document],
    ) -> list[Document]:

        return self._splitter.split_documents(documents)