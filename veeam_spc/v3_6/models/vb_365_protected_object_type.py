from enum import StrEnum


class Vb365ProtectedObjectType(StrEnum):
    GROUP = "Group"
    SITE = "Site"
    TEAMS = "Teams"
    UNKNOWN = "Unknown"
    USER = "User"

    def __str__(self) -> str:
        return str(self.value)
