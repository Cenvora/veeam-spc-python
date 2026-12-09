from enum import StrEnum


class WindowsDiscoveryRuleMethod(StrEnum):
    AD = "AD"
    MANUAL = "Manual"
    NETWORKBASED = "NetworkBased"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
