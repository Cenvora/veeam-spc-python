from enum import StrEnum


class InvoiceChargeMeasure(StrEnum):
    BYTES = "Bytes"
    DAYS = "Days"
    GB = "GB"
    HOURS = "Hours"
    KB = "KB"
    MB = "MB"
    MINUTES = "Minutes"
    MONTHS = "Months"
    NONE = "None"
    PB = "PB"
    SECONDS = "Seconds"
    TB = "TB"
    UNITS = "Units"
    WEEKS = "Weeks"

    def __str__(self) -> str:
        return str(self.value)
