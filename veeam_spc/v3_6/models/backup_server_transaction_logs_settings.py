from enum import StrEnum


class BackupServerTransactionLogsSettings(StrEnum):
    COPYONLY = "copyOnly"
    PROCESS = "process"

    def __str__(self) -> str:
        return str(self.value)
