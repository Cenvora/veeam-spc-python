from enum import StrEnum


class ProtectedComputerManagedByConsoleOperationMode(StrEnum):
    SERVER = "Server"
    UNKNOWN = "Unknown"
    WORKSTATION = "Workstation"

    def __str__(self) -> str:
        return str(self.value)
