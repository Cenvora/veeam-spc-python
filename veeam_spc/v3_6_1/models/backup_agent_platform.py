from enum import StrEnum


class BackupAgentPlatform(StrEnum):
    CLOUD = "Cloud"
    PHYSICAL = "Physical"
    UNKNOWN = "Unknown"
    VIRTUAL = "Virtual"

    def __str__(self) -> str:
        return str(self.value)
