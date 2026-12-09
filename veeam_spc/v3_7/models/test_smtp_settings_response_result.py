from enum import StrEnum


class TestSmtpSettingsResponseResult(StrEnum):
    AUTHENTICATIONERROR = "AuthenticationError"
    CONNECTIONERROR = "ConnectionError"
    OK = "Ok"

    def __str__(self) -> str:
        return str(self.value)
