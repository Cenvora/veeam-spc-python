from enum import StrEnum


class SubscriptionPlanPublicCloudRemoteFreeArchiveUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
