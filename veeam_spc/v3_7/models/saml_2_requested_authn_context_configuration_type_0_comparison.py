from enum import StrEnum


class Saml2RequestedAuthnContextConfigurationType0Comparison(StrEnum):
    BETTER = "Better"
    EXACT = "Exact"
    MAXIMUM = "Maximum"
    MINIMUM = "Minimum"

    def __str__(self) -> str:
        return str(self.value)
