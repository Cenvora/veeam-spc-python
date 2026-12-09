from enum import StrEnum


class LinuxPostgreSqlApplicationAwareProcessingSettingsAuthType(StrEnum):
    PSQLPASSWORD = "PSQLPassword"
    PSQLPASSWORDFILE = "PSQLPasswordFile"
    PSQLPEER = "PSQLPeer"

    def __str__(self) -> str:
        return str(self.value)
