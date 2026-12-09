from enum import StrEnum


class InvoiceType(StrEnum):
    INVOICE = "Invoice"
    QUOTAUSAGE = "QuotaUsage"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
