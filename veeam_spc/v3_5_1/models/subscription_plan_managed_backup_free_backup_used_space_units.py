from enum import StrEnum


class SubscriptionPlanManagedBackupFreeBackupUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
