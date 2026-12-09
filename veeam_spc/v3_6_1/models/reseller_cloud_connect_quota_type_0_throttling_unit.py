from enum import StrEnum


class ResellerCloudConnectQuotaType0ThrottlingUnit(StrEnum):
    KBYTEPERSEC = "KbytePerSec"
    MBITPERSEC = "MbitPerSec"
    MBYTEPERSEC = "MbytePerSec"

    def __str__(self) -> str:
        return str(self.value)
