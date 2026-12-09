from enum import StrEnum


class CurrentLicenseUsageWorkloadUnitType(StrEnum):
    INSTANCES = "Instances"
    POINTS = "Points"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
