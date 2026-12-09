from enum import StrEnum


class Vb365JobItemGroupGroupType(StrEnum):
    DISTRIBUTION = "Distribution"
    DYNAMICDISTRIBUTION = "DynamicDistribution"
    OFFICE365 = "Office365"
    SECURITY = "Security"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
