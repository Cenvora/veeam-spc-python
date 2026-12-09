from enum import StrEnum


class VdcVaultSubscriptionStatus(StrEnum):
    ACTIVE = "Active"
    SUSPENDED = "Suspended"
    TERMINATED = "Terminated"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
