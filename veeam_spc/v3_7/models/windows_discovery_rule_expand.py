from enum import StrEnum


class WindowsDiscoveryRuleExpand(StrEnum):
    DISCOVERYRULE = "DiscoveryRule"

    def __str__(self) -> str:
        return str(self.value)
