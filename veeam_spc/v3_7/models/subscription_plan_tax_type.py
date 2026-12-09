from enum import StrEnum


class SubscriptionPlanTaxType(StrEnum):
    GST = "GST"
    SALESTAX = "SalesTax"
    UNKNOWN = "Unknown"
    VAT = "VAT"

    def __str__(self) -> str:
        return str(self.value)
