from enum import StrEnum


class PublicCloudApplianceConnectionValidationErrorType(StrEnum):
    CERTIFICATE = "Certificate"
    NONE = "None"
    OTHER = "Other"

    def __str__(self) -> str:
        return str(self.value)
