from enum import StrEnum


class LinuxDiscoveryCredentialsType(StrEnum):
    LINUXBASED = "LinuxBased"
    LINUXCERTIFICATE = "LinuxCertificate"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
