from enum import StrEnum


class DownloadMacManagementPackagePackageType(StrEnum):
    SH = "sh"
    ZIP = "zip"

    def __str__(self) -> str:
        return str(self.value)
