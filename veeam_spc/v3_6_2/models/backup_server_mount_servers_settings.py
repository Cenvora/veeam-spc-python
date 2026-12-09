from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.backup_server_mount_server_settings_type import (
    BackupServerMountServerSettingsType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_server_mount_server_settings import (
        BackupServerMountServerSettings,
    )


T = TypeVar("T", bound="BackupServerMountServersSettings")


@_attrs_define
class BackupServerMountServersSettings:
    """
    Attributes:
        type_ (BackupServerMountServerSettingsType): Mount server platform.
        windows (BackupServerMountServerSettings | None | Unset): Windows-based mount server settings.
        linux (BackupServerMountServerSettings | None | Unset): Linux-based mount server settings.
    """

    type_: BackupServerMountServerSettingsType
    windows: BackupServerMountServerSettings | None | Unset = UNSET
    linux: BackupServerMountServerSettings | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.backup_server_mount_server_settings import (
            BackupServerMountServerSettings,
        )

        type_ = self.type_.value

        windows: dict[str, Any] | None | Unset
        if isinstance(self.windows, Unset):
            windows = UNSET
        elif isinstance(self.windows, BackupServerMountServerSettings):
            windows = self.windows.to_dict()
        else:
            windows = self.windows

        linux: dict[str, Any] | None | Unset
        if isinstance(self.linux, Unset):
            linux = UNSET
        elif isinstance(self.linux, BackupServerMountServerSettings):
            linux = self.linux.to_dict()
        else:
            linux = self.linux

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if windows is not UNSET:
            field_dict["windows"] = windows
        if linux is not UNSET:
            field_dict["linux"] = linux

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_server_mount_server_settings import (
            BackupServerMountServerSettings,
        )

        d = dict(src_dict)
        type_ = BackupServerMountServerSettingsType(d.pop("type"))

        def _parse_windows(
            data: object,
        ) -> BackupServerMountServerSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                windows_type_0 = BackupServerMountServerSettings.from_dict(data)

                return windows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupServerMountServerSettings | None | Unset, data)

        windows = _parse_windows(d.pop("windows", UNSET))

        def _parse_linux(
            data: object,
        ) -> BackupServerMountServerSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                linux_type_0 = BackupServerMountServerSettings.from_dict(data)

                return linux_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupServerMountServerSettings | None | Unset, data)

        linux = _parse_linux(d.pop("linux", UNSET))

        backup_server_mount_servers_settings = cls(
            type_=type_,
            windows=windows,
            linux=linux,
        )

        backup_server_mount_servers_settings.additional_properties = d
        return backup_server_mount_servers_settings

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
