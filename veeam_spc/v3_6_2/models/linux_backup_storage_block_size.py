from enum import StrEnum


class LinuxBackupStorageBlockSize(StrEnum):
    LAN512KB = "Lan512KB"
    LOCAL1MB = "Local1MB"
    LOCALPB4MB = "LocalPb4MB"
    UNKNOWN = "Unknown"
    WAN256KB = "Wan256KB"

    def __str__(self) -> str:
        return str(self.value)
