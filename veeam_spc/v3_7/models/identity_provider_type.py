from enum import StrEnum


class IdentityProviderType(StrEnum):
    SAML2 = "SAML2"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
