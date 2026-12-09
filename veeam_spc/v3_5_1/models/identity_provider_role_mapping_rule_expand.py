from enum import StrEnum


class IdentityProviderRoleMappingRuleExpand(StrEnum):
    IDENTITYPROVIDER = "IdentityProvider"

    def __str__(self) -> str:
        return str(self.value)
