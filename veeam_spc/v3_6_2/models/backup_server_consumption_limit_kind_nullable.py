from enum import StrEnum


class BackupServerConsumptionLimitKindNullable(StrEnum):
    PB = "PB"
    TB = "TB"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
