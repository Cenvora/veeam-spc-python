from enum import StrEnum


class BrandingSettingsManagedOrganizationsBrandingPolicy(StrEnum):
    ALLOWCUSTOMIZATION = "AllowCustomization"
    FORCEINHERITANCE = "ForceInheritance"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
