from enum import StrEnum


class BackupAgentGuiMode(StrEnum):
    FULL = "Full"
    READONLY = "ReadOnly"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
