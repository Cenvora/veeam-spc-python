from enum import StrEnum


class ActiveAlarmArea(StrEnum):
    VONE = "vone"
    VSPC = "vspc"

    def __str__(self) -> str:
        return str(self.value)
