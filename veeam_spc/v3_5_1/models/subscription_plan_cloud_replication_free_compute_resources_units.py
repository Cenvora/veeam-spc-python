from enum import StrEnum


class SubscriptionPlanCloudReplicationFreeComputeResourcesUnits(StrEnum):
    DAYS = "Days"
    HOURS = "Hours"
    MINUTES = "Minutes"
    MONTHS = "Months"
    WEEKS = "Weeks"

    def __str__(self) -> str:
        return str(self.value)
