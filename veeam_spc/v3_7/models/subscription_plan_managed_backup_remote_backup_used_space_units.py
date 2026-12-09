from enum import StrEnum


class SubscriptionPlanManagedBackupRemoteBackupUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
