from enum import StrEnum


class WindowsActiveDirectoryBasedDiscoveryRuleInputAdMethod(StrEnum):
    CUSTOM = "Custom"
    QUERY = "Query"
    SEARCH = "Search"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
