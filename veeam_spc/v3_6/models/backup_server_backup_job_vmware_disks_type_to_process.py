from enum import StrEnum


class BackupServerBackupJobVmwareDisksTypeToProcess(StrEnum):
    ALLDISKS = "AllDisks"
    SELECTEDDISKS = "SelectedDisks"
    SYSTEMONLY = "SystemOnly"

    def __str__(self) -> str:
        return str(self.value)
