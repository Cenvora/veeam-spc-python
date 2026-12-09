from enum import StrEnum


class GetLabelsScope(StrEnum):
    AGENTS = "Agents"
    VBRREPOSITORIES = "VbrRepositories"

    def __str__(self) -> str:
        return str(self.value)
