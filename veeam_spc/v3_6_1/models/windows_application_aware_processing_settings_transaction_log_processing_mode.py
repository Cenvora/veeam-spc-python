from enum import StrEnum


class WindowsApplicationAwareProcessingSettingsTransactionLogProcessingMode(StrEnum):
    PERFORMCOPYONLY = "PerformCopyOnly"
    PROCESSTRANSACTIONLOGSWITHJOB = "ProcessTransactionLogsWithJob"

    def __str__(self) -> str:
        return str(self.value)
