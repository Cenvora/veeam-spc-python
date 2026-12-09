from enum import StrEnum


class UserProfileTitle(StrEnum):
    MISS = "Miss"
    MR = "Mr"
    MRS = "Mrs"
    MS = "Ms"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
