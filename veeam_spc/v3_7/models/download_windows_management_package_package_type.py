from enum import StrEnum


class DownloadWindowsManagementPackagePackageType(StrEnum):
    EXE = "exe"
    MSI = "msi"

    def __str__(self) -> str:
        return str(self.value)
