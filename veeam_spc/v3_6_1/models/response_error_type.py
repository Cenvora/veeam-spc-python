from enum import StrEnum


class ResponseErrorType(StrEnum):
    LOGICAL = "logical"
    RETRYABLELOGICAL = "retryableLogical"
    SECURITY = "security"
    TRANSPORT = "transport"
    UNSPECIFIED = "unspecified"

    def __str__(self) -> str:
        return str(self.value)
