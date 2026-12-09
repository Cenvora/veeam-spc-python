from enum import StrEnum


class CustomWelcomeEmailTemplateOrganizationScope(StrEnum):
    CHILDOBJECTS = "ChildObjects"
    CURRENTOBJECT = "CurrentObject"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
