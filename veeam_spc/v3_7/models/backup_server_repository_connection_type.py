from enum import StrEnum


class BackupServerRepositoryConnectionType(StrEnum):
    DIRECT = "Direct"
    SELECTEDGATEWAY = "SelectedGateway"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
