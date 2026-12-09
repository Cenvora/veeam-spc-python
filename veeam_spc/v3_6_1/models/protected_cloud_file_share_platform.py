from enum import StrEnum


class ProtectedCloudFileSharePlatform(StrEnum):
    AMAZON = "Amazon"
    AZURE = "Azure"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
