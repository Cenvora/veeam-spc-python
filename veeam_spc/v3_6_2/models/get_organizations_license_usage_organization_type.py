from enum import StrEnum


class GetOrganizationsLicenseUsageOrganizationType(StrEnum):
    COMPANY = "Company"
    PROVIDER = "Provider"
    RESELLER = "Reseller"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
