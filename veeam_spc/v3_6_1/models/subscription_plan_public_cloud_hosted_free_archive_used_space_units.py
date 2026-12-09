from enum import StrEnum


class SubscriptionPlanPublicCloudHostedFreeArchiveUsedSpaceUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
