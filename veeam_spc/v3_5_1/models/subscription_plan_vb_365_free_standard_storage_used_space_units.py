from enum import StrEnum


class SubscriptionPlanVb365FreeStandardStorageUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
