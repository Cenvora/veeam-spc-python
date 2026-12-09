from enum import StrEnum


class SubscriptionPlanFileShareBackupFileShareHostedBackupUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
