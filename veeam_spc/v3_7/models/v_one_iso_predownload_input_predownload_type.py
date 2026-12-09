from enum import StrEnum


class VOneIsoPredownloadInputPredownloadType(StrEnum):
    PATCH = "Patch"
    REGULAR = "Regular"

    def __str__(self) -> str:
        return str(self.value)
