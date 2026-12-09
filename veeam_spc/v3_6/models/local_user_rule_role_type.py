from enum import StrEnum


class LocalUserRuleRoleType(StrEnum):
    OPERATOR = "operator"
    PORTALADMINISTRATOR = "portalAdministrator"
    READONLYOPERATOR = "readonlyOperator"
    SITEADMINISTRATOR = "siteAdministrator"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
