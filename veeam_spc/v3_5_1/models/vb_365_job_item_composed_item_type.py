from enum import StrEnum


class Vb365JobItemComposedItemType(StrEnum):
    GROUP = "Group"
    ONEDRIVEFOLDERS = "OneDriveFolders"
    PARTIALORGANIZATION = "PartialOrganization"
    PERSONALSITES = "PersonalSites"
    SITE = "Site"
    TEAM = "Team"
    UNKNOWN = "Unknown"
    USER = "User"

    def __str__(self) -> str:
        return str(self.value)
