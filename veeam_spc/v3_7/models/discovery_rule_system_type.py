from enum import StrEnum


class DiscoveryRuleSystemType(StrEnum):
    LINUX = "Linux"
    UNKNOWN = "Unknown"
    WINDOWS = "Windows"

    def __str__(self) -> str:
        return str(self.value)
