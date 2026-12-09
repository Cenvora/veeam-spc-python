from enum import StrEnum


class VOneDeploymentLicenseSettingsLicenseSource(StrEnum):
    ANSWERXML = "AnswerXml"
    LICENSEFILECONTENT = "LicenseFileContent"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
