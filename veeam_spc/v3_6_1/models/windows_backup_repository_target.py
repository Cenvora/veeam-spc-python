from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_cache_settings import BackupCacheSettings
    from ..models.windows_backup_server_connection_options import (
        WindowsBackupServerConnectionOptions,
    )
    from ..models.windows_policy_target_credentials import (
        WindowsPolicyTargetCredentials,
    )


T = TypeVar("T", bound="WindowsBackupRepositoryTarget")


@_attrs_define
class WindowsBackupRepositoryTarget:
    """
    Attributes:
        backup_server (WindowsBackupServerConnectionOptions):
        credentials (None | Unset | WindowsPolicyTargetCredentials): Credentials of a user account that has access to
            the backup repository.
            > If no user credentials are specified, backup job uses the Microsoft Entra ID computer account.
        backup_cache_settings (BackupCacheSettings | None | Unset): Local backup cache settings.
            > The `null` value indicates that local backup cache is disabled.
    """

    backup_server: WindowsBackupServerConnectionOptions
    credentials: None | Unset | WindowsPolicyTargetCredentials = UNSET
    backup_cache_settings: BackupCacheSettings | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.backup_cache_settings import BackupCacheSettings
        from ..models.windows_policy_target_credentials import (
            WindowsPolicyTargetCredentials,
        )

        backup_server = self.backup_server.to_dict()

        credentials: dict[str, Any] | None | Unset
        if isinstance(self.credentials, Unset):
            credentials = UNSET
        elif isinstance(self.credentials, WindowsPolicyTargetCredentials):
            credentials = self.credentials.to_dict()
        else:
            credentials = self.credentials

        backup_cache_settings: dict[str, Any] | None | Unset
        if isinstance(self.backup_cache_settings, Unset):
            backup_cache_settings = UNSET
        elif isinstance(self.backup_cache_settings, BackupCacheSettings):
            backup_cache_settings = self.backup_cache_settings.to_dict()
        else:
            backup_cache_settings = self.backup_cache_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "backupServer": backup_server,
            }
        )
        if credentials is not UNSET:
            field_dict["credentials"] = credentials
        if backup_cache_settings is not UNSET:
            field_dict["backupCacheSettings"] = backup_cache_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_cache_settings import BackupCacheSettings
        from ..models.windows_backup_server_connection_options import (
            WindowsBackupServerConnectionOptions,
        )
        from ..models.windows_policy_target_credentials import (
            WindowsPolicyTargetCredentials,
        )

        d = dict(src_dict)
        backup_server = WindowsBackupServerConnectionOptions.from_dict(
            d.pop("backupServer")
        )

        def _parse_credentials(
            data: object,
        ) -> None | Unset | WindowsPolicyTargetCredentials:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credentials_type_0 = WindowsPolicyTargetCredentials.from_dict(data)

                return credentials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsPolicyTargetCredentials, data)

        credentials = _parse_credentials(d.pop("credentials", UNSET))

        def _parse_backup_cache_settings(
            data: object,
        ) -> BackupCacheSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backup_cache_settings_type_0 = BackupCacheSettings.from_dict(data)

                return backup_cache_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupCacheSettings | None | Unset, data)

        backup_cache_settings = _parse_backup_cache_settings(
            d.pop("backupCacheSettings", UNSET)
        )

        windows_backup_repository_target = cls(
            backup_server=backup_server,
            credentials=credentials,
            backup_cache_settings=backup_cache_settings,
        )

        windows_backup_repository_target.additional_properties = d
        return windows_backup_repository_target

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
