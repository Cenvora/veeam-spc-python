from enum import StrEnum


class SubscriptionPlanCloudBackupArchiveTierUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
