from enum import StrEnum


class SubscriptionPlanManagedBackupRemoteRepositorySpaceUsageAlgorithm(StrEnum):
    ALLOCATED = "Allocated"
    CONSUMED = "Consumed"
    GRANULAR = "Granular"

    def __str__(self) -> str:
        return str(self.value)
