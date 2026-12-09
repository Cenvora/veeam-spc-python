from enum import StrEnum


class WindowsOracleTransactionLogHandlingSettingsArchivedLogsRetentionMode(StrEnum):
    DELETELOGSOLDERTHANHOURS = "DeleteLogsOlderThanHours"
    DELETELOGSOVERGB = "DeleteLogsOverGb"
    DONOTDELETEARCHIVEDLOGS = "DoNotDeleteArchivedLogs"

    def __str__(self) -> str:
        return str(self.value)
