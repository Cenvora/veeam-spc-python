from enum import StrEnum


class ResellerPermissionsNullableItem(StrEnum):
    REST = "REST"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
