from enum import StrEnum


class SubscriptionPlanVb365RemoteFreeArchiveStorageUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
