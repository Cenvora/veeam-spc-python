from enum import StrEnum


class LinuxNetworkBasedDiscoveryRuleExpand(StrEnum):
    DISCOVERYRULE = "DiscoveryRule"
    LINUXDISCOVERYRULE = "LinuxDiscoveryRule"

    def __str__(self) -> str:
        return str(self.value)
