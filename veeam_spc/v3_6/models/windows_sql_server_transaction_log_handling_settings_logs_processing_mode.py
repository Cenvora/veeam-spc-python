from enum import StrEnum


class WindowsSqlServerTransactionLogHandlingSettingsLogsProcessingMode(StrEnum):
    BACKUPLOGSPERIODICALLY = "BackupLogsPeriodically"
    DONOTTRUNCATELOGS = "DoNotTruncateLogs"
    TRUNCATELOGS = "TruncateLogs"

    def __str__(self) -> str:
        return str(self.value)
