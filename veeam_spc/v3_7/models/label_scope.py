from enum import StrEnum


class LabelScope(StrEnum):
    AGENTS = "Agents"
    VBRREPOSITORIES = "VbrRepositories"

    def __str__(self) -> str:
        return str(self.value)
