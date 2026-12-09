from enum import StrEnum


class PulseLicenseInputType(StrEnum):
    INTERNAL = "Internal"
    REMOVED_1 = "REMOVED_1"
    RENTAL = "Rental"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
