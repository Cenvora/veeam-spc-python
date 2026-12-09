from enum import StrEnum


class ProviderExpand(StrEnum):
    ORGANIZATION = "Organization"

    def __str__(self) -> str:
        return str(self.value)
