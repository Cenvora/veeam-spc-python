from enum import StrEnum


class SingleLicenseReportReportStatus(StrEnum):
    APPROVALREQUIRED = "ApprovalRequired"
    APPROVED = "Approved"
    FINALIZATION = "Finalization"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
