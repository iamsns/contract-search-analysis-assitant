from abc import ABC, abstractmethod
from pathlib import Path


class BaseLoader(ABC):

    @abstractmethod
    async def load(self, file_path: Path) -> str:
        """
        Load a document and return its extracted text.
        """
        raise NotImplementedError