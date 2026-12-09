from enum import StrEnum


class SobrRepositoryTier(StrEnum):
    ARCHIVE = "Archive"
    CAPACITY = "Capacity"
    NONE = "None"
    PERFORMANCE = "Performance"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
