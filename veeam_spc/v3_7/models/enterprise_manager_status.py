from enum import StrEnum


class EnterpriseManagerStatus(StrEnum):
    HEALTHY = "Healthy"
    INACCESSIBLE = "Inaccessible"
    OUTOFDATE = "OutofDate"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
