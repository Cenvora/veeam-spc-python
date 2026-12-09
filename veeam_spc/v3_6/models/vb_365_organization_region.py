from enum import StrEnum


class Vb365OrganizationRegion(StrEnum):
    CHINA = "China"
    DEFAULT = "Default"
    GERMANY = "Germany"
    UNKNOWN = "Unknown"
    USDEFENCE = "USDefence"
    USGOVERNMENT = "USGovernment"

    def __str__(self) -> str:
        return str(self.value)
