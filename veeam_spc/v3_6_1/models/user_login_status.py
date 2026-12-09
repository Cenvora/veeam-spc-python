from enum import StrEnum


class UserLoginStatus(StrEnum):
    DISABLED = "disabled"
    DISABLEDDUESYSTEMCOMPONENTSRESTRICTIONS = "disabledDueSystemComponentsRestrictions"
    DISABLEDDUETOCOMPANY = "disabledDueToCompany"
    DISABLEDDUETOSYSTEM = "disabledDueToSystem"
    DISABLEDDUETOTENANT = "disabledDueToTenant"
    DISABLEDDUETOUSER = "disabledDueToUser"
    ENABLED = "enabled"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
