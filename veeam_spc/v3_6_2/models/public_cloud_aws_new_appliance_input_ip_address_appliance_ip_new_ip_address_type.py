from enum import StrEnum


class PublicCloudAwsNewApplianceInputIpAddressApplianceIpNewIpAddressType(StrEnum):
    DYNAMIC = "dynamic"
    STATIC = "static"

    def __str__(self) -> str:
        return str(self.value)
