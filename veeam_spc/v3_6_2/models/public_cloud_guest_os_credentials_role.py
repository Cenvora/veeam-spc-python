from enum import StrEnum


class PublicCloudGuestOsCredentialsRole(StrEnum):
    COMPANYADMINISTRATOR = "companyAdministrator"
    SERVICEPROVIDERADMINISTRATOR = "serviceProviderAdministrator"

    def __str__(self) -> str:
        return str(self.value)
