from enum import StrEnum


class WindowsBackupTargetTargetType(StrEnum):
    BACKUPREPOSITORY = "BackupRepository"
    CLOUDREPOSITORY = "CloudRepository"
    LOCALFOLDER = "LocalFolder"
    OBJECTSTORAGE = "ObjectStorage"
    ONEDRIVE = "OneDrive"
    SHAREDFOLDER = "SharedFolder"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
