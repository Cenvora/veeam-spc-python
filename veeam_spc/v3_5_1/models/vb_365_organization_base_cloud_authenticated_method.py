from enum import StrEnum


class Vb365OrganizationBaseCloudAuthenticatedMethod(StrEnum):
    BASIC = "Basic"
    MODERN = "Modern"
    MODERNWITHLEGACYPROTOCOLS = "ModernWithLegacyProtocols"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
