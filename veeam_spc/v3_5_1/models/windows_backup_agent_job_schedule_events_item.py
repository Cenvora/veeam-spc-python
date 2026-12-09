from enum import StrEnum


class WindowsBackupAgentJobScheduleEventsItem(StrEnum):
    ATLOCK = "AtLock"
    ATLOGOFF = "AtLogoff"
    UNKNOWN = "Unknown"
    WHENBACKUPTARGETISCONNECTED = "WhenBackupTargetIsConnected"

    def __str__(self) -> str:
        return str(self.value)
