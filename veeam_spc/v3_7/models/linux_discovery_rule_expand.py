from enum import StrEnum


class LinuxDiscoveryRuleExpand(StrEnum):
    DISCOVERYRULE = "DiscoveryRule"

    def __str__(self) -> str:
        return str(self.value)
