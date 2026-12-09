from enum import StrEnum


class BackupPolicyTypeReadonly(StrEnum):
    CLIENT = "Client"
    PREDEFINED = "Predefined"
    PROVIDER = "Provider"
    RESELLER = "Reseller"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
