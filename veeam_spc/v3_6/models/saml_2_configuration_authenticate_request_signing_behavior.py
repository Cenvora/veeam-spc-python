from enum import StrEnum


class Saml2ConfigurationAuthenticateRequestSigningBehavior(StrEnum):
    ALWAYS = "Always"
    IFIDPWANTAUTHNREQUESTSSIGNED = "IfIdpWantAuthnRequestsSigned"
    NEVER = "Never"

    def __str__(self) -> str:
        return str(self.value)
