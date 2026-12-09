from enum import StrEnum


class WinContextType(StrEnum):
    APPLICATIONDIRECTORY = "applicationDirectory"
    DOMAIN = "domain"
    MACHINE = "machine"

    def __str__(self) -> str:
        return str(self.value)
