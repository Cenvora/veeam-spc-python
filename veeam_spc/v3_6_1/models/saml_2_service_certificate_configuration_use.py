from enum import StrEnum


class Saml2ServiceCertificateConfigurationUse(StrEnum):
    BOTH = "Both"
    ENCRYPTION = "Encryption"
    SIGNING = "Signing"

    def __str__(self) -> str:
        return str(self.value)
