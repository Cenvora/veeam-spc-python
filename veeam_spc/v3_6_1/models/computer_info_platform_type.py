from enum import StrEnum


class ComputerInfoPlatformType(StrEnum):
    AMAZON = "Amazon"
    AZURE = "Azure"
    GOOGLE = "Google"
    HYPERV = "HyperV"
    LINUX = "Linux"
    MAC = "Mac"
    OTHER = "Other"
    UNKNOWN = "Unknown"
    VSPHERE = "vSphere"
    WINDOWS = "Windows"

    def __str__(self) -> str:
        return str(self.value)
