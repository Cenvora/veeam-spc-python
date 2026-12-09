from enum import StrEnum


class UnverifiedAgentType(StrEnum):
    CLIENT = "Client"
    CLOUDCONNECT = "CloudConnect"
    HOSTED = "Hosted"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
