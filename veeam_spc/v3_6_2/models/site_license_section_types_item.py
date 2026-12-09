from enum import StrEnum


class SiteLicenseSectionTypesItem(StrEnum):
    ALL = "All"
    INSTANCE = "Instance"
    SOCKET = "Socket"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
