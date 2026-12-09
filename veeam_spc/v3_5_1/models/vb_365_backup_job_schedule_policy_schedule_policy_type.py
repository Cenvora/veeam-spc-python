from enum import StrEnum


class Vb365BackupJobSchedulePolicySchedulePolicyType(StrEnum):
    DAILY = "Daily"
    MANUALONLY = "ManualOnly"
    PERIODICALLY = "Periodically"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
