from enum import StrEnum


class OrganizationLocationType(StrEnum):
    CUSTOM = "Custom"
    DEFAULT = "Default"
    HOSTED = "Hosted"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
