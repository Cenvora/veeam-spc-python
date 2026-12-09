from enum import StrEnum


class SubscriptionPlanCloudBackupCloudRepositorySpaceUsageAlgorithm(StrEnum):
    ALLOCATED = "Allocated"
    CONSUMED = "Consumed"
    GRANULAR = "Granular"

    def __str__(self) -> str:
        return str(self.value)
