from enum import StrEnum


class ResellerExpand(StrEnum):
    ORGANIZATION = "Organization"

    def __str__(self) -> str:
        return str(self.value)
