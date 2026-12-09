from enum import StrEnum


class ProtectedComputerManagedByBackupServerPlatformType(StrEnum):
    LINUX = "Linux"
    MAC = "Mac"
    UNKNOWN = "Unknown"
    WINDOWS = "Windows"

    def __str__(self) -> str:
        return str(self.value)
