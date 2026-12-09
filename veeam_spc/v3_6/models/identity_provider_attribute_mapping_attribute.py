from enum import StrEnum


class IdentityProviderAttributeMappingAttribute(StrEnum):
    ADDRESS = "Address"
    FIRSTNAME = "FirstName"
    LASTNAME = "LastName"
    NAME = "Name"
    PHONE = "Phone"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
