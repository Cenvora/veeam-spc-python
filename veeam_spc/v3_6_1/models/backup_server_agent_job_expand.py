from enum import StrEnum


class BackupServerAgentJobExpand(StrEnum):
    BACKUPSERVERJOB = "BackupServerJob"

    def __str__(self) -> str:
        return str(self.value)
