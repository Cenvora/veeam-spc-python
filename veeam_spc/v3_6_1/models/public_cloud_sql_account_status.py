from enum import StrEnum


class PublicCloudSqlAccountStatus(StrEnum):
    AVAILABLE = "Available"
    REMOVING = "Removing"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
