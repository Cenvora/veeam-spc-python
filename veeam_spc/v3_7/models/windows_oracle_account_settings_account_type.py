from enum import StrEnum


class WindowsOracleAccountSettingsAccountType(StrEnum):
    ORACLE = "Oracle"
    WINDOWS = "Windows"

    def __str__(self) -> str:
        return str(self.value)
