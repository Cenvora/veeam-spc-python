from enum import StrEnum


class VdcStorageVaultExpand(StrEnum):
    VDCVAULTCOUNTRY = "VdcVaultCountry"
    VDCVAULTDATACENTER = "VdcVaultDataCenter"
    VDCVAULTSUBSCRIPTION = "VdcVaultSubscription"
    VDCVAULTTENANT = "VdcVaultTenant"

    def __str__(self) -> str:
        return str(self.value)
