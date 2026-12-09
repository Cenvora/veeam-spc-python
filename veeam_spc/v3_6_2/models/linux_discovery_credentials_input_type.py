from enum import StrEnum


class LinuxDiscoveryCredentialsInputType(StrEnum):
    LINUXBASED = "LinuxBased"
    LINUXCERTIFICATE = "LinuxCertificate"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
