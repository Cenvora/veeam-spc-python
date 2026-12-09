from enum import StrEnum


class BackupServerBackupVmJobSubtype(StrEnum):
    HYPERV = "HyperV"
    NUTANIXAHV = "NutanixAhv"
    OVIRTKVM = "OVirtKvm"
    PROXMOXVE = "ProxmoxVe"
    SCALECOMPUTING = "ScaleComputing"
    UNKNOWN = "Unknown"
    VCD = "Vcd"
    VSPHERE = "VSphere"

    def __str__(self) -> str:
        return str(self.value)
