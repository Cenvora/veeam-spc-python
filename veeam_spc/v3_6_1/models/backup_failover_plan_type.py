from enum import StrEnum


class BackupFailoverPlanType(StrEnum):
    CLOUD = "Cloud"
    LOCAL = "Local"
    TENANT = "Tenant"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
