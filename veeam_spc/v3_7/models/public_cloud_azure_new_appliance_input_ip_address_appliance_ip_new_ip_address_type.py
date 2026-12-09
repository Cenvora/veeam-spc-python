from enum import StrEnum


class PublicCloudAzureNewApplianceInputIpAddressApplianceIpNewIpAddressType(StrEnum):
    DYNAMIC = "dynamic"
    STATIC = "static"

    def __str__(self) -> str:
        return str(self.value)
