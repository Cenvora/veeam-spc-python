from enum import StrEnum


class CloudTenantProductVersionInfoProductType(StrEnum):
    UNKNOWN = "Unknown"
    VBR = "VBR"

    def __str__(self) -> str:
        return str(self.value)
