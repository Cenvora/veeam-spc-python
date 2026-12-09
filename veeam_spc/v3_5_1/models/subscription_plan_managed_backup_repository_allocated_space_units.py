from enum import StrEnum


class SubscriptionPlanManagedBackupRepositoryAllocatedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
