from enum import StrEnum


class WindowsActiveDirectoryBasedDiscoveryRuleAdMethod(StrEnum):
    CUSTOM = "Custom"
    QUERY = "Query"
    SEARCH = "Search"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
