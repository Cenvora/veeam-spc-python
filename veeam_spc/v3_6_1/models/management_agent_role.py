from enum import StrEnum


class ManagementAgentRole(StrEnum):
    CLIENT = "Client"
    MASTER = "Master"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
