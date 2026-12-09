from enum import StrEnum


class ManagementAgentConnectionStatus(StrEnum):
    INACCESSIBLE = "Inaccessible"
    ONLINE = "Online"
    REJECTED = "Rejected"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
