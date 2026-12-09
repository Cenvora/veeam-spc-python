from enum import StrEnum


class Saml2ContactPersonConfigurationType(StrEnum):
    ADMINISTRATIVE = "Administrative"
    BILLING = "Billing"
    OTHER = "Other"
    SUPPORT = "Support"
    TECHNICAL = "Technical"

    def __str__(self) -> str:
        return str(self.value)
