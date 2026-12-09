from enum import StrEnum


class DiscoveredComputerBackupAgentManagementStatus(StrEnum):
    MANAGEDBYCONSOLE = "ManagedByConsole"
    MANAGEDBYVBR = "ManagedByVBR"
    UNKNOWN = "Unknown"
    UNMANAGED = "UnManaged"

    def __str__(self) -> str:
        return str(self.value)
