from enum import StrEnum


class LinuxPostgreSqlApplicationAwareProcessingSettingsProcessingType(StrEnum):
    DISABLEPROCESS = "DisableProcess"
    REQUIRESUCCESS = "RequireSuccess"
    TRYPROCESS = "TryProcess"

    def __str__(self) -> str:
        return str(self.value)
