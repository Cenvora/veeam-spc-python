from enum import StrEnum


class Saml2IdentityProviderConfigurationBinding(StrEnum):
    ARTIFACT = "Artifact"
    HTTPPOST = "HttpPost"
    HTTPREDIRECT = "HttpRedirect"

    def __str__(self) -> str:
        return str(self.value)
