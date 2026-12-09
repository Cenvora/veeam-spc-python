from enum import StrEnum


class BrandingSettingsPortalColorTheme(StrEnum):
    BLUE = "Blue"
    GREEN = "Green"
    RED = "Red"
    TURQUOISE = "Turquoise"
    UNKNOWN = "Unknown"
    YELLOW = "Yellow"

    def __str__(self) -> str:
        return str(self.value)
