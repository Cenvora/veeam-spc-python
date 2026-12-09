from enum import StrEnum


class PulseLicenseAssignStatus(StrEnum):
    ASSIGNED = "Assigned"
    ASSIGNING = "Assigning"
    EDITING = "Editing"
    FAILEDTOASSIGN = "FailedToAssign"
    FAILEDTOEDIT = "FailedToEdit"
    FAILEDTOREVOKE = "FailedToRevoke"
    NOTASSIGNED = "NotAssigned"
    REVOKING = "Revoking"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
