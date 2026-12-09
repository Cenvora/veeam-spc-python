from enum import StrEnum


class ScheduledDeploymentTaskType(StrEnum):
    DEPLOYVBR = "deployVbr"
    PATCHVBR = "patchVbr"
    UNKNOWN = "unknown"
    UPGRADEVBR = "upgradeVbr"

    def __str__(self) -> str:
        return str(self.value)
