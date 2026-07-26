from typing import Any


class AppException(Exception):
    """
    Base exception for the application.
    """

    def __init__(
        self,
        message: str,
        *,
        error_code: str | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        self.message = message
        self.error_code = error_code
        self.details = details or {}

        super().__init__(message)
        
        
class ValidationError(AppException):
    """
    Base class for validation failures.
    """
    
class FileMissingError(ValidationError):

    def __init__(self):
        super().__init__(
            message="No file uploaded.",
            error_code="FILE_MISSING",
        )


class FilenameMissingError(ValidationError):

    def __init__(self):
        super().__init__(
            message="Filename is missing.",
            error_code="FILENAME_MISSING",
        )


class InvalidExtensionError(ValidationError):

    def __init__(
        self,
        extension: str,
        allowed_extensions: set[str],
    ):
        super().__init__(
            message=f"Unsupported file type '{extension}'.",
            error_code="INVALID_EXTENSION",
            details={
                "extension": extension,
                "allowed_extensions": sorted(allowed_extensions),
            },
        )


class InvalidContentTypeError(ValidationError):

    def __init__(
        self,
        content_type: str,
        allowed_types: set[str],
    ):
        super().__init__(
            message="Invalid content type.",
            error_code="INVALID_CONTENT_TYPE",
            details={
                "content_type": content_type,
                "allowed_types": sorted(allowed_types),
            },
        )


class FileTooLargeError(ValidationError):

    def __init__(
        self,
        max_size: int,
        actual_size: int,
    ):
        super().__init__(
            message=f"Maximum allowed file size is {max_size // 1024} KB.",
            error_code="FILE_TOO_LARGE",
            details={
                "max_size": max_size,
                "actual_size": actual_size,
            },
        )