from enum import StrEnum


class ProxyProduct(StrEnum):
    VEEAMBACKUPMICROSOFT365 = "VeeamBackupMicrosoft365"
    VEEAMBACKUPREPLICATION = "VeeamBackupReplication"
    VEEAMONE = "VeeamONE"

    def __str__(self) -> str:
        return str(self.value)
