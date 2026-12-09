from enum import StrEnum


class EPublicCloudObjectCreatingState(StrEnum):
    CREATING = "Creating"
    FAILED = "Failed"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)
