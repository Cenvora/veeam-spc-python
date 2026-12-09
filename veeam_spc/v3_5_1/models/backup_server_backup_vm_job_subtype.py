from enum import StrEnum


class BackupServerBackupVmJobSubtype(StrEnum):
    HYPERV = "HyperV"
    UNKNOWN = "Unknown"
    VCD = "Vcd"
    VSPHERE = "VSphere"

    def __str__(self) -> str:
        return str(self.value)
