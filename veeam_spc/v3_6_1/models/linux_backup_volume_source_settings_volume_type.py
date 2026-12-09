from enum import StrEnum


class LinuxBackupVolumeSourceSettingsVolumeType(StrEnum):
    BTRFS = "BTRFS"
    DEVICE = "Device"
    LVM = "LVM"
    MOUNTPOINT = "MountPoint"

    def __str__(self) -> str:
        return str(self.value)
