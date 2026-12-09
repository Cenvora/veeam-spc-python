from enum import StrEnum


class OAuth2SignInParametersNavigationMode(StrEnum):
    REDIRECT = "redirect"

    def __str__(self) -> str:
        return str(self.value)
