from enum import StrEnum


class SubscriptionPlanFileShareBackupFileShareArchiveUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
