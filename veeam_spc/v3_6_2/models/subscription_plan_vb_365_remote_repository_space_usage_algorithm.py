from enum import StrEnum


class SubscriptionPlanVb365RemoteRepositorySpaceUsageAlgorithm(StrEnum):
    ALLOCATED = "Allocated"
    CONSUMED = "Consumed"
    GRANULAR = "Granular"

    def __str__(self) -> str:
        return str(self.value)
