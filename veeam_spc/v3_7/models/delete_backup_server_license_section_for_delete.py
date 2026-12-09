from enum import StrEnum


class DeleteBackupServerLicenseSectionForDelete(StrEnum):
    ALL = "All"
    INSTANCE = "Instance"
    SOCKET = "Socket"

    def __str__(self) -> str:
        return str(self.value)
