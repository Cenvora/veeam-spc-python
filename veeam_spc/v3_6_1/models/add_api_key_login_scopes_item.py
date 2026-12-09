from enum import StrEnum


class AddApiKeyLoginScopesItem(StrEnum):
    INTEGRATION = "integration"
    REST = "rest"
    UI = "ui"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
