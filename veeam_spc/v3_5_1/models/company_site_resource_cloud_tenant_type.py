from enum import StrEnum


class CompanySiteResourceCloudTenantType(StrEnum):
    GENERAL = "General"
    UNKNOWN = "Unknown"
    VCD = "VCD"

    def __str__(self) -> str:
        return str(self.value)
