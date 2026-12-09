from enum import StrEnum


class Vb365CopyJobSchedulePolicySchedulePolicyType(StrEnum):
    DAILYATTIME = "DailyAtTime"
    IMMEDIATE = "Immediate"
    PERIODICALLY = "Periodically"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
