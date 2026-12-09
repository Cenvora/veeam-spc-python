from enum import StrEnum


class LinuxMySqlApplicationAwareProcessingSettingsAuthType(StrEnum):
    MYSQLPASSWORD = "MySQLPassword"
    MYSQLPASSWORDFILE = "MySQLPasswordFile"

    def __str__(self) -> str:
        return str(self.value)
