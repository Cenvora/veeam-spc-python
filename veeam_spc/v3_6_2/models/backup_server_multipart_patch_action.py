from enum import StrEnum


class BackupServerMultipartPatchAction(StrEnum):
    EXECUTEFILE = "ExecuteFile"
    REPLACEFILESANDRESTART = "ReplaceFilesAndRestart"

    def __str__(self) -> str:
        return str(self.value)
