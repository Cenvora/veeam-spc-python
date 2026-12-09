from enum import StrEnum


class WebhookAuthType(StrEnum):
    BASICAUTH = "BasicAuth"
    BEARERTOKEN = "BearerToken"
    CUSTOMHEADER = "CustomHeader"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)
