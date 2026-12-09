from enum import StrEnum


class VdcVaultSubscriptionType(StrEnum):
    AWS = "Aws"
    AZURE = "Azure"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
