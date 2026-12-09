from enum import StrEnum


class ProtectedComputerManagedByConsoleJobTargetType(StrEnum):
    CLOUD = "Cloud"
    LOCAL = "Local"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
