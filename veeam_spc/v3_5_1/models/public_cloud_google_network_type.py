from enum import StrEnum


class PublicCloudGoogleNetworkType(StrEnum):
    SHARED = "Shared"
    STANDALONE = "Standalone"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
