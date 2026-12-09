from enum import StrEnum


class ActiveDirectoryTreeNodeType(StrEnum):
    COMMONNAME = "CommonName"
    DOMAINCOMPONENT = "DomainComponent"
    ORGANIZATIONALUNIT = "OrganizationalUnit"

    def __str__(self) -> str:
        return str(self.value)
