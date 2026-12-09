from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.windows_application_aware_processing_settings_transaction_log_processing_mode import (
    WindowsApplicationAwareProcessingSettingsTransactionLogProcessingMode,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.share_point_account_settings import SharePointAccountSettings
    from ..models.windows_job_script_settings import WindowsJobScriptSettings
    from ..models.windows_oracle_transaction_log_handling_settings import (
        WindowsOracleTransactionLogHandlingSettings,
    )
    from ..models.windows_sql_server_transaction_log_handling_settings import (
        WindowsSqlServerTransactionLogHandlingSettings,
    )


T = TypeVar("T", bound="WindowsApplicationAwareProcessingSettings")


@_attrs_define
class WindowsApplicationAwareProcessingSettings:
    """
    Attributes:
        enabled (bool | Unset): Indicates whether the application-aware processing is enabled. Default: False.
        transaction_log_processing_mode (WindowsApplicationAwareProcessingSettingsTransactionLogProcessingMode | Unset):
            Application-aware processing type. Default:
            WindowsApplicationAwareProcessingSettingsTransactionLogProcessingMode.PROCESSTRANSACTIONLOGSWITHJOB.
        sql_server_transaction_log_handling_settings (None | Unset | WindowsSqlServerTransactionLogHandlingSettings):
            Transaction log handling settings for Microsoft SQL Server.
        oracle_transaction_log_handling_settings (None | Unset | WindowsOracleTransactionLogHandlingSettings): Archived
            log handling settings for Oracle database.
        share_point_account_settings (None | SharePointAccountSettings | Unset): Microsoft SharePoint account settings.
        script_settings (None | Unset | WindowsJobScriptSettings): Execution settings for pre-freeze and post-thaw
            scripts.
    """

    enabled: bool | Unset = False
    transaction_log_processing_mode: (
        WindowsApplicationAwareProcessingSettingsTransactionLogProcessingMode | Unset
    ) = WindowsApplicationAwareProcessingSettingsTransactionLogProcessingMode.PROCESSTRANSACTIONLOGSWITHJOB
    sql_server_transaction_log_handling_settings: (
        None | Unset | WindowsSqlServerTransactionLogHandlingSettings
    ) = UNSET
    oracle_transaction_log_handling_settings: (
        None | Unset | WindowsOracleTransactionLogHandlingSettings
    ) = UNSET
    share_point_account_settings: None | SharePointAccountSettings | Unset = UNSET
    script_settings: None | Unset | WindowsJobScriptSettings = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.share_point_account_settings import SharePointAccountSettings
        from ..models.windows_job_script_settings import WindowsJobScriptSettings
        from ..models.windows_oracle_transaction_log_handling_settings import (
            WindowsOracleTransactionLogHandlingSettings,
        )
        from ..models.windows_sql_server_transaction_log_handling_settings import (
            WindowsSqlServerTransactionLogHandlingSettings,
        )

        enabled = self.enabled

        transaction_log_processing_mode: str | Unset = UNSET
        if not isinstance(self.transaction_log_processing_mode, Unset):
            transaction_log_processing_mode = self.transaction_log_processing_mode.value

        sql_server_transaction_log_handling_settings: dict[str, Any] | None | Unset
        if isinstance(self.sql_server_transaction_log_handling_settings, Unset):
            sql_server_transaction_log_handling_settings = UNSET
        elif isinstance(
            self.sql_server_transaction_log_handling_settings,
            WindowsSqlServerTransactionLogHandlingSettings,
        ):
            sql_server_transaction_log_handling_settings = (
                self.sql_server_transaction_log_handling_settings.to_dict()
            )
        else:
            sql_server_transaction_log_handling_settings = (
                self.sql_server_transaction_log_handling_settings
            )

        oracle_transaction_log_handling_settings: dict[str, Any] | None | Unset
        if isinstance(self.oracle_transaction_log_handling_settings, Unset):
            oracle_transaction_log_handling_settings = UNSET
        elif isinstance(
            self.oracle_transaction_log_handling_settings,
            WindowsOracleTransactionLogHandlingSettings,
        ):
            oracle_transaction_log_handling_settings = (
                self.oracle_transaction_log_handling_settings.to_dict()
            )
        else:
            oracle_transaction_log_handling_settings = (
                self.oracle_transaction_log_handling_settings
            )

        share_point_account_settings: dict[str, Any] | None | Unset
        if isinstance(self.share_point_account_settings, Unset):
            share_point_account_settings = UNSET
        elif isinstance(self.share_point_account_settings, SharePointAccountSettings):
            share_point_account_settings = self.share_point_account_settings.to_dict()
        else:
            share_point_account_settings = self.share_point_account_settings

        script_settings: dict[str, Any] | None | Unset
        if isinstance(self.script_settings, Unset):
            script_settings = UNSET
        elif isinstance(self.script_settings, WindowsJobScriptSettings):
            script_settings = self.script_settings.to_dict()
        else:
            script_settings = self.script_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if transaction_log_processing_mode is not UNSET:
            field_dict["transactionLogProcessingMode"] = transaction_log_processing_mode
        if sql_server_transaction_log_handling_settings is not UNSET:
            field_dict["sqlServerTransactionLogHandlingSettings"] = (
                sql_server_transaction_log_handling_settings
            )
        if oracle_transaction_log_handling_settings is not UNSET:
            field_dict["oracleTransactionLogHandlingSettings"] = (
                oracle_transaction_log_handling_settings
            )
        if share_point_account_settings is not UNSET:
            field_dict["sharePointAccountSettings"] = share_point_account_settings
        if script_settings is not UNSET:
            field_dict["scriptSettings"] = script_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.share_point_account_settings import SharePointAccountSettings
        from ..models.windows_job_script_settings import WindowsJobScriptSettings
        from ..models.windows_oracle_transaction_log_handling_settings import (
            WindowsOracleTransactionLogHandlingSettings,
        )
        from ..models.windows_sql_server_transaction_log_handling_settings import (
            WindowsSqlServerTransactionLogHandlingSettings,
        )

        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        _transaction_log_processing_mode = d.pop("transactionLogProcessingMode", UNSET)
        transaction_log_processing_mode: (
            WindowsApplicationAwareProcessingSettingsTransactionLogProcessingMode
            | Unset
        )
        if isinstance(_transaction_log_processing_mode, Unset):
            transaction_log_processing_mode = UNSET
        else:
            transaction_log_processing_mode = (
                WindowsApplicationAwareProcessingSettingsTransactionLogProcessingMode(
                    _transaction_log_processing_mode
                )
            )

        def _parse_sql_server_transaction_log_handling_settings(
            data: object,
        ) -> None | Unset | WindowsSqlServerTransactionLogHandlingSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sql_server_transaction_log_handling_settings_type_0 = (
                    WindowsSqlServerTransactionLogHandlingSettings.from_dict(data)
                )

                return sql_server_transaction_log_handling_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | Unset | WindowsSqlServerTransactionLogHandlingSettings, data
            )

        sql_server_transaction_log_handling_settings = (
            _parse_sql_server_transaction_log_handling_settings(
                d.pop("sqlServerTransactionLogHandlingSettings", UNSET)
            )
        )

        def _parse_oracle_transaction_log_handling_settings(
            data: object,
        ) -> None | Unset | WindowsOracleTransactionLogHandlingSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                oracle_transaction_log_handling_settings_type_0 = (
                    WindowsOracleTransactionLogHandlingSettings.from_dict(data)
                )

                return oracle_transaction_log_handling_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | Unset | WindowsOracleTransactionLogHandlingSettings, data
            )

        oracle_transaction_log_handling_settings = (
            _parse_oracle_transaction_log_handling_settings(
                d.pop("oracleTransactionLogHandlingSettings", UNSET)
            )
        )

        def _parse_share_point_account_settings(
            data: object,
        ) -> None | SharePointAccountSettings | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                share_point_account_settings_type_0 = (
                    SharePointAccountSettings.from_dict(data)
                )

                return share_point_account_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SharePointAccountSettings | Unset, data)

        share_point_account_settings = _parse_share_point_account_settings(
            d.pop("sharePointAccountSettings", UNSET)
        )

        def _parse_script_settings(
            data: object,
        ) -> None | Unset | WindowsJobScriptSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                script_settings_type_0 = WindowsJobScriptSettings.from_dict(data)

                return script_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsJobScriptSettings, data)

        script_settings = _parse_script_settings(d.pop("scriptSettings", UNSET))

        windows_application_aware_processing_settings = cls(
            enabled=enabled,
            transaction_log_processing_mode=transaction_log_processing_mode,
            sql_server_transaction_log_handling_settings=sql_server_transaction_log_handling_settings,
            oracle_transaction_log_handling_settings=oracle_transaction_log_handling_settings,
            share_point_account_settings=share_point_account_settings,
            script_settings=script_settings,
        )

        windows_application_aware_processing_settings.additional_properties = d
        return windows_application_aware_processing_settings

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
