from enum import StrEnum


class LinuxDiscoveryRuleMethod(StrEnum):
    MANUAL = "Manual"
    NETWORKBASED = "NetworkBased"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
