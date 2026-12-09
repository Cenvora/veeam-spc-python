from enum import StrEnum


class Collation(StrEnum):
    IGNORECASE = "ignorecase"
    LEXICOGRAPHIC = "lexicographic"
    ORDINAL = "ordinal"

    def __str__(self) -> str:
        return str(self.value)
