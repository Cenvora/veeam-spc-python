from enum import StrEnum


class PublicCloudGuestOsCredentialsInputRole(StrEnum):
    COMPANYADMINISTRATOR = "companyAdministrator"
    SERVICEPROVIDERADMINISTRATOR = "serviceProviderAdministrator"

    def __str__(self) -> str:
        return str(self.value)
