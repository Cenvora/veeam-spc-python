from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.backup_server_mount_server_type import BackupServerMountServerType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_server_mount_server_options import (
        BackupServerMountServerOptions,
    )


T = TypeVar("T", bound="MountServer")


@_attrs_define
class MountServer:
    """
    Attributes:
        id (UUID | Unset):
        type_ (BackupServerMountServerType | None | Unset):
        settings (BackupServerMountServerOptions | None | Unset):
        is_default (bool | None | Unset):
    """

    id: UUID | Unset = UNSET
    type_: BackupServerMountServerType | None | Unset = UNSET
    settings: BackupServerMountServerOptions | None | Unset = UNSET
    is_default: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.backup_server_mount_server_options import (
            BackupServerMountServerOptions,
        )

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        elif isinstance(self.type_, BackupServerMountServerType):
            type_ = self.type_.value
        else:
            type_ = self.type_

        settings: dict[str, Any] | None | Unset
        if isinstance(self.settings, Unset):
            settings = UNSET
        elif isinstance(self.settings, BackupServerMountServerOptions):
            settings = self.settings.to_dict()
        else:
            settings = self.settings

        is_default: bool | None | Unset
        if isinstance(self.is_default, Unset):
            is_default = UNSET
        else:
            is_default = self.is_default

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if settings is not UNSET:
            field_dict["settings"] = settings
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_server_mount_server_options import (
            BackupServerMountServerOptions,
        )

        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        def _parse_type_(data: object) -> BackupServerMountServerType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_0 = BackupServerMountServerType(data)

                return type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupServerMountServerType | None | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_settings(
            data: object,
        ) -> BackupServerMountServerOptions | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                settings_type_0 = BackupServerMountServerOptions.from_dict(data)

                return settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupServerMountServerOptions | None | Unset, data)

        settings = _parse_settings(d.pop("settings", UNSET))

        def _parse_is_default(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_default = _parse_is_default(d.pop("isDefault", UNSET))

        mount_server = cls(
            id=id,
            type_=type_,
            settings=settings,
            is_default=is_default,
        )

        mount_server.additional_properties = d
        return mount_server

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
