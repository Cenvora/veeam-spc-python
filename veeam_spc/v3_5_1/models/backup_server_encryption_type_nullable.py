from enum import StrEnum


class BackupServerEncryptionTypeNullable(StrEnum):
    BYKMS = "ByKms"
    BYUSERPASSWORD = "ByUserPassword"

    def __str__(self) -> str:
        return str(self.value)
