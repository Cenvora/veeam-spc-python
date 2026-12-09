from enum import StrEnum


class OrgContainerType(StrEnum):
    CUSTOM = "Custom"
    DEFAULTCOMPANIES = "DefaultCompanies"
    DEFAULTRESELLERS = "DefaultResellers"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
