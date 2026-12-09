from enum import StrEnum


class LocalUserRuleObjectType(StrEnum):
    ALL = "all"
    CLOUDCONNECT = "cloudConnect"
    COMPANY = "company"

    def __str__(self) -> str:
        return str(self.value)
