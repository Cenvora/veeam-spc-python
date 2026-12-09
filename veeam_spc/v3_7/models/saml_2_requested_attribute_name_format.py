from enum import StrEnum


class Saml2RequestedAttributeNameFormat(StrEnum):
    BASIC = "Basic"
    UNSPECIFIED = "Unspecified"
    URI = "Uri"

    def __str__(self) -> str:
        return str(self.value)
