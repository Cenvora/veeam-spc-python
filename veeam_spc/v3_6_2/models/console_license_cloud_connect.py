from enum import StrEnum


class ConsoleLicenseCloudConnect(StrEnum):
    ENTERPRISE = "Enterprise"
    NO = "No"
    UNKNOWN = "Unknown"
    YES = "Yes"

    def __str__(self) -> str:
        return str(self.value)
