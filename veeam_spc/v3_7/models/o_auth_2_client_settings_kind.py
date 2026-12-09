from enum import StrEnum


class OAuth2ClientSettingsKind(StrEnum):
    AZURE = "Azure"
    AZURECHINACLOUD = "AzureChinaCloud"
    AZUREGERMANY = "AzureGermany"
    AZUREGOVCLOUD = "AzureGovCloud"
    GOOGLE = "Google"

    def __str__(self) -> str:
        return str(self.value)
