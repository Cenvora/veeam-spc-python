from enum import StrEnum


class BackupServerVmJobObjectPlatform(StrEnum):
    HPEMORPHEUSVMESSENTIALS = "HpeMorpheusVmEssentials"
    HYPERV = "HyperV"
    NUTANIXAHV = "NutanixAhv"
    OVIRTKVM = "OVirtKvm"
    PROXMOXVE = "ProxmoxVe"
    SCALECOMPUTING = "ScaleComputing"
    UNKNOWN = "Unknown"
    VCD = "Vcd"
    VSPHERE = "vSphere"

    def __str__(self) -> str:
        return str(self.value)
