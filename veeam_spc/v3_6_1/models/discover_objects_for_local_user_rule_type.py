from enum import StrEnum


class DiscoverObjectsForLocalUserRuleType(StrEnum):
    WINNTGROUP = "winNTGroup"
    WINNTUSER = "winNTUser"

    def __str__(self) -> str:
        return str(self.value)
