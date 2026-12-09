from enum import StrEnum


class ChangeInvoicePaidStateStatus(StrEnum):
    PAID = "Paid"
    UNPAID = "Unpaid"

    def __str__(self) -> str:
        return str(self.value)
