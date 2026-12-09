from enum import StrEnum


class ConsoleLicensePackage(StrEnum):
    BACKUP = "Backup"
    ESSENTIALS = "Essentials"
    NONE = "None"
    ONE = "ONE"
    ORCHESTRATOR = "Orchestrator"
    STARTER = "Starter"
    SUITE = "Suite"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
