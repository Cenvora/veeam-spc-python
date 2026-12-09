from enum import StrEnum


class BackupProxyType(StrEnum):
    CDP = "CDP"
    FILE = "File"
    HYPERV = "HyperV"
    HYPERVOFFHOST = "HyperVOffhost"
    UNKNOWN = "Unknown"
    VSPHERE = "vSphere"

    def __str__(self) -> str:
        return str(self.value)
