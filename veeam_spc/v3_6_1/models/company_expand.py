from enum import StrEnum


class CompanyExpand(StrEnum):
    ORGANIZATION = "Organization"

    def __str__(self) -> str:
        return str(self.value)
