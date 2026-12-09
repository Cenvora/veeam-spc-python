from enum import StrEnum


class BackupServerCdpReplicationJobShortTermRetentionUnit(StrEnum):
    DAYS = "Days"
    HOURS = "Hours"
    MINUTES = "Minutes"
    SECONDS = "Seconds"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
