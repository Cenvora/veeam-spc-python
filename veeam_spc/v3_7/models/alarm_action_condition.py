from enum import StrEnum


class AlarmActionCondition(StrEnum):
    ALLSTATES = "AllStates"
    ERRORSANDWARNINGS = "ErrorsAndWarnings"
    ERRORSONLY = "ErrorsOnly"

    def __str__(self) -> str:
        return str(self.value)
