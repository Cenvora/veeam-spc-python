from enum import StrEnum


class WindowsPolicyPeriodicallyLogBackupSettingsBackupRetentionMode(StrEnum):
    KEEPLASTDAYS = "KeepLastDays"
    UNTILBACKUPISDELETED = "UntilBackupIsDeleted"

    def __str__(self) -> str:
        return str(self.value)
