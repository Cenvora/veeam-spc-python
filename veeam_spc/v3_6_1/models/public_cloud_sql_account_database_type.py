from enum import StrEnum


class PublicCloudSqlAccountDatabaseType(StrEnum):
    AWSSQL = "AwsSql"
    AZURESQL = "AzureSql"
    GCPMYSQLBUILTIN = "GcpMySqlBuiltIn"
    GCPPOSTGRES = "GcpPostgres"

    def __str__(self) -> str:
        return str(self.value)
