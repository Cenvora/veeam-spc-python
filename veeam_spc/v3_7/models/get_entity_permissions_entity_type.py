from enum import StrEnum


class GetEntityPermissionsEntityType(StrEnum):
    COMPANY = "Company"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
