from enum import StrEnum


class LinuxOracleApplicationAwareProcessingSettingsProcessingType(StrEnum):
    DISABLEPROCESS = "DisableProcess"
    REQUIRESUCCESS = "RequireSuccess"
    TRYPROCESS = "TryProcess"

    def __str__(self) -> str:
        return str(self.value)
