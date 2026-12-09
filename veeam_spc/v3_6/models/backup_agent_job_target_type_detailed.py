from enum import StrEnum


class BackupAgentJobTargetTypeDetailed(StrEnum):
    BACKUPREPOSITORY = "BackupRepository"
    CLOUDREPOSITORY = "CloudRepository"
    LOCALFOLDER = "LocalFolder"
    SHAREDFOLDER = "SharedFolder"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
