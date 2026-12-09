from enum import StrEnum


class VdcVaultSubscriptionType(StrEnum):
    AZURE = "Azure"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
