from enum import StrEnum


class AlarmActionType(StrEnum):
    EXECUTELOCALSCRIPT = "ExecuteLocalScript"
    EXECUTEREMOTESCRIPT = "ExecuteRemoteScript"
    SENDCUSTOMEMAIL = "SendCustomEmail"
    SENDGLOBALEMAIL = "SendGlobalEmail"
    SENDWEBHOOK = "SendWebhook"

    def __str__(self) -> str:
        return str(self.value)
