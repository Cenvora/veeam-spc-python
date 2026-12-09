from enum import StrEnum


class WindowsCustomDiscoveryRuleExpand(StrEnum):
    DISCOVERYRULE = "DiscoveryRule"
    WINDOWSDISCOVERYRULE = "WindowsDiscoveryRule"

    def __str__(self) -> str:
        return str(self.value)
