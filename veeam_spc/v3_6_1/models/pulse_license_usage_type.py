from enum import StrEnum


class PulseLicenseUsageType(StrEnum):
    INTERNALUSE = "InternalUse"
    MULTICUSTOMERUSE = "MultiCustomerUse"
    SINGLECUSTOMERUSE = "SingleCustomerUse"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
