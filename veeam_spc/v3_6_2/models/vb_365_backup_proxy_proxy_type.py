from enum import StrEnum


class Vb365BackupProxyProxyType(StrEnum):
    DOMAIN = "Domain"
    LOCAL = "Local"
    UNKNOWN = "Unknown"
    WORKGROUP = "Workgroup"

    def __str__(self) -> str:
        return str(self.value)
