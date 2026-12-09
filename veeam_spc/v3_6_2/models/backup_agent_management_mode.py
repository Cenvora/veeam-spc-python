from enum import StrEnum


class BackupAgentManagementMode(StrEnum):
    MANAGEDBYCONSOLE = "ManagedByConsole"
    MANAGEDBYVBR = "ManagedByVBR"
    UNKNOWN = "Unknown"
    UNMANAGED = "UnManaged"

    def __str__(self) -> str:
        return str(self.value)
