from enum import StrEnum


class PublicCloudFileShareType(StrEnum):
    AWSEFS = "AwsEfs"
    AWSFSX = "AwsFsx"
    AZUREFILES = "AzureFiles"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
