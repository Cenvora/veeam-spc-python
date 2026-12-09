from enum import StrEnum


class BackupServerEmailNotificationType(StrEnum):
    USECUSTOMNOTIFICATIONSETTINGS = "UseCustomNotificationSettings"
    USEGLOBALNOTIFICATIONSETTINGS = "UseGlobalNotificationSettings"

    def __str__(self) -> str:
        return str(self.value)
