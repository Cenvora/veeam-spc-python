from enum import StrEnum


class DiscoveredComputerStatus(StrEnum):
    ERROR = "Error"
    OFFLINE = "Offline"
    ONLINE = "Online"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
