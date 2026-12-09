from enum import StrEnum


class VdcVaultSubscriptionManagedOrganizationType(StrEnum):
    CLIENT = "Client"
    PROVIDER = "Provider"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
