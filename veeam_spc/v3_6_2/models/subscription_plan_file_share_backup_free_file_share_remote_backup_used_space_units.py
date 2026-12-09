from enum import StrEnum


class SubscriptionPlanFileShareBackupFreeFileShareRemoteBackupUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
