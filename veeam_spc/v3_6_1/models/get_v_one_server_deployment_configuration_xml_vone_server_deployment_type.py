from enum import StrEnum


class GetVOneServerDeploymentConfigurationXmlVoneServerDeploymentType(StrEnum):
    INSTALLATION = "installation"
    UPGRADE = "upgrade"

    def __str__(self) -> str:
        return str(self.value)
