from enum import StrEnum


class VdcVaultType(StrEnum):
    STANDARD = "Standard"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
