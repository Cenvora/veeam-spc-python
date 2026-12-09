from enum import StrEnum


class WindowsWorkstationJobPeriodicalScheduleSettingsShutdownAction(StrEnum):
    BACKUPONCEPOWEREDON = "BackupOncePoweredOn"
    SKIPBACKUP = "SkipBackup"

    def __str__(self) -> str:
        return str(self.value)
