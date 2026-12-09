from enum import StrEnum


class GetVb365ProtectedObjectsOrderDirection(StrEnum):
    ASCENDING = "ascending"
    DESCENDING = "descending"

    def __str__(self) -> str:
        return str(self.value)
