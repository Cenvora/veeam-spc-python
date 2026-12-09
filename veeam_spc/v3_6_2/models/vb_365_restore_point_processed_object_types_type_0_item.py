from enum import StrEnum


class Vb365RestorePointProcessedObjectTypesType0Item(StrEnum):
    ARCHIVE = "Archive"
    MAILBOX = "Mailbox"
    ONEDRIVE = "OneDrive"
    SITE = "Site"
    TEAM = "Team"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
