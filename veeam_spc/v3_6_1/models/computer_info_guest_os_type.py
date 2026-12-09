from enum import StrEnum


class ComputerInfoGuestOsType(StrEnum):
    DOMAINCONTROLLER = "DomainController"
    LINUX = "Linux"
    MAC = "Mac"
    SERVER = "Server"
    UNKNOWN = "Unknown"
    WORKSTATION = "Workstation"

    def __str__(self) -> str:
        return str(self.value)
