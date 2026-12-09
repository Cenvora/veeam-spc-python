from enum import StrEnum


class VbrDeploymentLicenseSettingsLicenseSource(StrEnum):
    ANSWERXML = "AnswerXml"
    LICENSEFILECONTENT = "LicenseFileContent"
    LICENSEUID = "LicenseUid"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
