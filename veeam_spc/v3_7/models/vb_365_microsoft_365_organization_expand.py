from enum import StrEnum


class Vb365Microsoft365OrganizationExpand(StrEnum):
    ORGANIZATIONBASE = "OrganizationBase"

    def __str__(self) -> str:
        return str(self.value)
