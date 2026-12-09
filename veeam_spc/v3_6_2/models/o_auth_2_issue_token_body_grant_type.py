from enum import StrEnum


class OAuth2IssueTokenBodyGrantType(StrEnum):
    AS = "as"
    AUTHORIZATION_CODE = "authorization_code"
    MFA = "mfa"
    PASSWORD = "password"
    PUBLIC_KEY = "public_key"
    REFRESH_TOKEN = "refresh_token"

    def __str__(self) -> str:
        return str(self.value)
