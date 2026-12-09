from enum import StrEnum


class MachinesNetworkTrustOptionsTrustOption(StrEnum):
    ALL = "All"
    KNOWNLIST = "KnownList"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
