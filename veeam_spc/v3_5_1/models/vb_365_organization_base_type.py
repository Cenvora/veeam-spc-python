from enum import StrEnum


class Vb365OrganizationBaseType(StrEnum):
    HYBRID = "Hybrid"
    MICROSOFT365 = "Microsoft365"
    ONPREMISES = "OnPremises"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
