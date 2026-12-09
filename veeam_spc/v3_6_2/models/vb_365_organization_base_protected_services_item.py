from enum import StrEnum


class Vb365OrganizationBaseProtectedServicesItem(StrEnum):
    EXCHANGEONLINE = "ExchangeOnline"
    MICROSOFTEXCHANGESERVER = "MicrosoftExchangeServer"
    MICROSOFTSHAREPOINTSERVER = "MicrosoftSharePointServer"
    MICROSOFTTEAMS = "MicrosoftTeams"
    MICROSOFTTEAMSCHATS = "MicrosoftTeamsChats"
    SHAREPOINTONLINEANDONEDRIVEFORBUSINESS = "SharePointOnlineAndOneDriveForBusiness"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
