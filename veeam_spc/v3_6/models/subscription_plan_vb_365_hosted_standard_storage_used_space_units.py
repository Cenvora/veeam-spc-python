from enum import StrEnum


class SubscriptionPlanVb365HostedStandardStorageUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
