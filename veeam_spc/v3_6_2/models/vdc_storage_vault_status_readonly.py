from enum import StrEnum


class VdcStorageVaultStatusReadonly(StrEnum):
    ACTIVE = "Active"
    DELETING = "Deleting"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
