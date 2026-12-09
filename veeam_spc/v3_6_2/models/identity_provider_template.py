from enum import StrEnum


class IdentityProviderTemplate(StrEnum):
    ADFS = "ADFS"
    CUSTOM = "Custom"
    KEYCLOAK = "Keycloak"
    OKTA = "Okta"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
