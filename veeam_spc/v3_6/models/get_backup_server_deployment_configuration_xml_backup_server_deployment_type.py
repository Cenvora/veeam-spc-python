from enum import StrEnum


class GetBackupServerDeploymentConfigurationXmlBackupServerDeploymentType(StrEnum):
    INSTALLATION = "installation"
    UPGRADE = "upgrade"

    def __str__(self) -> str:
        return str(self.value)
