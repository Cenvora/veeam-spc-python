from enum import StrEnum


class BackupPolicyAccessMode(StrEnum):
    PRIVATE = "Private"
    PUBLIC = "Public"

    def __str__(self) -> str:
        return str(self.value)
