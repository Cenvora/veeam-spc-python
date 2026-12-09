from enum import StrEnum


class PatchCustomWelcomeEmailTemplateOrganizationType(StrEnum):
    COMPANY = "Company"
    RESELLER = "Reseller"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
