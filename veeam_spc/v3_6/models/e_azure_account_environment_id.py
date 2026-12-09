from enum import StrEnum


class EAzureAccountEnvironmentId(StrEnum):
    CHINA = "China"
    GLOBAL = "Global"
    USGOVERNMENT = "UsGovernment"

    def __str__(self) -> str:
        return str(self.value)
