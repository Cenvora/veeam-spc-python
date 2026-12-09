from enum import StrEnum


class GetPublicCloudAzureDeviceCodeEnvironment(StrEnum):
    CHINA = "China"
    GERMANY = "Germany"
    GLOBAL = "Global"
    USGOVERNMENT = "UsGovernment"

    def __str__(self) -> str:
        return str(self.value)
