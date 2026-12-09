from enum import StrEnum


class WindowsIndexingSettingsIndexingType(StrEnum):
    EVERYTHING = "Everything"
    EXCEPTSPECIFIEDFOLDERS = "ExceptSpecifiedFolders"
    NONE = "None"
    SPECIFIEDFOLDERS = "SpecifiedFolders"

    def __str__(self) -> str:
        return str(self.value)
