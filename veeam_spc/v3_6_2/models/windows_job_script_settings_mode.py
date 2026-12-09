from enum import StrEnum


class WindowsJobScriptSettingsMode(StrEnum):
    DISABLED = "Disabled"
    FAILJOBONERROR = "FailJobOnError"
    IGNOREERRORS = "IgnoreErrors"

    def __str__(self) -> str:
        return str(self.value)
