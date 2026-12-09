from enum import StrEnum


class LocalUserRuleTypeReadOnly(StrEnum):
    WINNTGROUP = "winNTGroup"
    WINNTUSER = "winNTUser"

    def __str__(self) -> str:
        return str(self.value)
