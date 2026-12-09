from enum import StrEnum


class PatchEntityPermissionsEntityType(StrEnum):
    COMPANY = "Company"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
