from enum import StrEnum


class OAuth2ClientSettingsKind(StrEnum):
    AZURE = "Azure"
    GOOGLE = "Google"

    def __str__(self) -> str:
        return str(self.value)
