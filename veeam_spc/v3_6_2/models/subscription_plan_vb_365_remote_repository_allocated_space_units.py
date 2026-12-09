from enum import StrEnum


class SubscriptionPlanVb365RemoteRepositoryAllocatedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
