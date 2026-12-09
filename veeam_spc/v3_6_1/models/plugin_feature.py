from enum import StrEnum


class PluginFeature(StrEnum):
    AGENT = "Agent"
    DATAPURGE = "DataPurge"
    HEALTHMONITORING = "HealthMonitoring"
    LEASEDDATABASE = "LeasedDatabase"
    LOGSDOWNLOAD = "LogsDownload"
    READINESSCHECK = "ReadinessCheck"
    RESTAPIKEY = "RestApiKey"

    def __str__(self) -> str:
        return str(self.value)
