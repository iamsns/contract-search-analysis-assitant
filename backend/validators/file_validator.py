from pathlib import Path

from fastapi import UploadFile

from backend.core.exceptions import (
    FileMissingError,
    FilenameMissingError,
    InvalidContentTypeError,
    InvalidExtensionError,
    FileTooLargeError,
)


class FileValidator:

    async def validate_upload(
        self,
        file: UploadFile,
        max_size: int,
        allowed_extensions: set[str],
        allowed_content_types: set[str],
    ) -> None:

        if file is None:
            raise FileMissingError()

        if not file.filename:
            raise FilenameMissingError()

        extension = Path(file.filename).suffix.lower()

        if extension not in allowed_extensions:
            raise InvalidExtensionError(
                extension,
                allowed_extensions,
            )

        if file.content_type not in allowed_content_types:
            raise InvalidContentTypeError(
                file.content_type,
                allowed_content_types,
            )

        if file.size is not None and file.size > max_size:
            raise FileTooLargeError(
                max_size=max_size,
                actual_size=file.size,
            )