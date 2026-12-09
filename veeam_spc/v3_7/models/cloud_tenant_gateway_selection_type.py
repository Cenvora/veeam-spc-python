from enum import StrEnum


class CloudTenantGatewaySelectionType(StrEnum):
    GATEWAYPOOL = "GatewayPool"
    STANDALONEGATEWAYS = "StandaloneGateways"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
