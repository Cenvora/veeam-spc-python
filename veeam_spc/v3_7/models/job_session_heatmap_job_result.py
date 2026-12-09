from enum import StrEnum


class JobSessionHeatmapJobResult(StrEnum):
    FAILED = "Failed"
    SUCCESS = "Success"
    UNKNOWN = "Unknown"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
