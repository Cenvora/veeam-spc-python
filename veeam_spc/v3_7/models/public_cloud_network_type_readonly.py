from enum import StrEnum


class PublicCloudNetworkTypeReadonly(StrEnum):
    AWSVPC = "AwsVpc"
    AZUREVNET = "AzureVnet"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
