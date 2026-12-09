from enum import StrEnum


class VdcVaultSubscriptionEdition(StrEnum):
    ADVANCEDCORE = "AdvancedCore"
    ADVANCEDNONCORE = "AdvancedNonCore"
    FOUNDATIONCORE = "FoundationCore"
    FOUNDATIONNONCORE = "FoundationNonCore"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
