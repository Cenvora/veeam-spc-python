from enum import StrEnum


class LinuxIndexingSettingsIndexingType(StrEnum):
    EVERYFOLDERS = "EveryFolders"
    EXCEPTSPECIFIEDFOLDERS = "ExceptSpecifiedFolders"
    NONE = "None"
    SPECIFIEDFOLDERS = "SpecifiedFolders"

    def __str__(self) -> str:
        return str(self.value)
