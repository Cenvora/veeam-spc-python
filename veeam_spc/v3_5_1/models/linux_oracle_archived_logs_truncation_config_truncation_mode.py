from enum import StrEnum


class LinuxOracleArchivedLogsTruncationConfigTruncationMode(StrEnum):
    TRUNCATEBYAGE = "TruncateByAge"
    TRUNCATEBYSIZE = "TruncateBySize"
    TRUNCATEDISABLED = "TruncateDisabled"

    def __str__(self) -> str:
        return str(self.value)
