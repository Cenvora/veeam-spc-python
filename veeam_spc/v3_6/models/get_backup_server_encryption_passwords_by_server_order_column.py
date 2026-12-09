from enum import StrEnum


class GetBackupServerEncryptionPasswordsByServerOrderColumn(StrEnum):
    HINT = "Hint"
    MODIFICATIONTIME = "ModificationTime"

    def __str__(self) -> str:
        return str(self.value)
