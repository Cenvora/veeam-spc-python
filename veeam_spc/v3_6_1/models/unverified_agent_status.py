from enum import StrEnum


class UnverifiedAgentStatus(StrEnum):
    ACCEPTED = "Accepted"
    APPLYING = "Applying"
    INACCESSIBLE = "Inaccessible"
    PENDING = "Pending"
    REJECTED = "Rejected"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
