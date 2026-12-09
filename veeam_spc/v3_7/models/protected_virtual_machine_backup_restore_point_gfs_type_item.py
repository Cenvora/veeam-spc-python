from enum import StrEnum


class ProtectedVirtualMachineBackupRestorePointGfsTypeItem(StrEnum):
    MONTHLY = "Monthly,"
    QUARTERLY = "Quarterly,"
    WEEKLY = "Weekly,"
    YEARLY = "Yearly"

    def __str__(self) -> str:
        return str(self.value)
