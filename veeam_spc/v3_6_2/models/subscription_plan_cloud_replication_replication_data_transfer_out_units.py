from enum import StrEnum


class SubscriptionPlanCloudReplicationReplicationDataTransferOutUnits(StrEnum):
    GB = "GB"
    TB = "TB"

    def __str__(self) -> str:
        return str(self.value)
