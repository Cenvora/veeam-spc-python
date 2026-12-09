from enum import StrEnum


class LinuxCustomDiscoveryRuleExpand(StrEnum):
    DISCOVERYRULE = "DiscoveryRule"
    LINUXDISCOVERYRULE = "LinuxDiscoveryRule"

    def __str__(self) -> str:
        return str(self.value)
