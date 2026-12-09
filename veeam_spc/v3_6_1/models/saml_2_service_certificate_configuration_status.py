from enum import StrEnum


class Saml2ServiceCertificateConfigurationStatus(StrEnum):
    CURRENT = "Current"
    FUTURE = "Future"

    def __str__(self) -> str:
        return str(self.value)
