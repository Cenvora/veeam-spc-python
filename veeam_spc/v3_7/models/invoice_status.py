from enum import StrEnum


class InvoiceStatus(StrEnum):
    OVERDUE = "Overdue"
    PAID = "Paid"
    UNKNOWN = "Unknown"
    UNPAID = "Unpaid"

    def __str__(self) -> str:
        return str(self.value)
