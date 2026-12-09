from enum import StrEnum


class SubscriptionPlanType(StrEnum):
    PREDEFINED = "Predefined"
    PROVIDER = "Provider"
    RESELLER = "Reseller"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
