from enum import StrEnum


class BackupPolicySystemType(StrEnum):
    LINUX = "Linux"
    MAC = "Mac"
    UNKNOWN = "Unknown"
    WINDOWS = "Windows"

    def __str__(self) -> str:
        return str(self.value)
