from enum import StrEnum


class GetCustomWelcomeEmailTemplatesOrganizationScope(StrEnum):
    CHILDOBJECTS = "ChildObjects"
    CURRENTOBJECT = "CurrentObject"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
