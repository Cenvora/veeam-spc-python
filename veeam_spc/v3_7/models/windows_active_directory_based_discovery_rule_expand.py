from enum import StrEnum


class WindowsActiveDirectoryBasedDiscoveryRuleExpand(StrEnum):
    DISCOVERYRULE = "DiscoveryRule"
    WINDOWSDISCOVERYRULE = "WindowsDiscoveryRule"

    def __str__(self) -> str:
        return str(self.value)
