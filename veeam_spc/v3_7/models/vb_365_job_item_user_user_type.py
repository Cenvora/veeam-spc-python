from enum import StrEnum


class Vb365JobItemUserUserType(StrEnum):
    PUBLIC = "Public"
    SHARED = "Shared"
    UNKNOWN = "Unknown"
    USER = "User"

    def __str__(self) -> str:
        return str(self.value)
