from enum import StrEnum


class DeploymentLogStatus(StrEnum):
    FAILED = "failed"
    SUCCESS = "success"
    WARNING = "warning"

    def __str__(self) -> str:
        return str(self.value)
