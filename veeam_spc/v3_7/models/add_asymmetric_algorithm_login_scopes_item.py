from enum import StrEnum


class AddAsymmetricAlgorithmLoginScopesItem(StrEnum):
    INTEGRATION = "integration"
    REST = "rest"
    UI = "ui"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
