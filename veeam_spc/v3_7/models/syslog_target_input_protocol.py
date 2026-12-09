from enum import StrEnum


class SyslogTargetInputProtocol(StrEnum):
    TCP = "Tcp"
    UDP = "Udp"

    def __str__(self) -> str:
        return str(self.value)
