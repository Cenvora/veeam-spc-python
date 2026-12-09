from enum import StrEnum


class Vb365OrganizationBaseExpand(StrEnum):
    ORGANIZATIONDETAILS = "OrganizationDetails"
    VB365SERVER = "Vb365Server"

    def __str__(self) -> str:
        return str(self.value)
