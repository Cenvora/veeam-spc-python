from enum import StrEnum


class BackupServerAgentLicenseStatus(StrEnum):
    LICENSED = "Licensed"
    LICENSEREVOKED = "LicenseRevoked"
    UNKNOWN = "Unknown"
    UNLICENSED = "Unlicensed"

    def __str__(self) -> str:
        return str(self.value)
