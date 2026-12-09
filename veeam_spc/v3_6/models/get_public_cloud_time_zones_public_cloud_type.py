from enum import StrEnum


class GetPublicCloudTimeZonesPublicCloudType(StrEnum):
    AWS = "AWS"
    AZURE = "Azure"
    GOOGLE = "Google"

    def __str__(self) -> str:
        return str(self.value)
