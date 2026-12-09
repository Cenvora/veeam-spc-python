from enum import StrEnum


class GetBackupServerCredentialsByServerOrderColumn(StrEnum):
    DESCRIPTION = "Description"
    USERNAME = "Username"

    def __str__(self) -> str:
        return str(self.value)
