from enum import StrEnum


class PublicCloudPolicyTypeReadonly(StrEnum):
    CLOUDNETWORK = "CloudNetwork"
    DATABASE = "Database"
    FILESHARE = "FileShare"
    UNKNOWN = "Unknown"
    VIRTUALMACHINE = "VirtualMachine"

    def __str__(self) -> str:
        return str(self.value)
