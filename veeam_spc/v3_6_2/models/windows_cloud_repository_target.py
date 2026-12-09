from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_cache_settings import BackupCacheSettings


T = TypeVar("T", bound="WindowsCloudRepositoryTarget")


@_attrs_define
class WindowsCloudRepositoryTarget:
    """
    Attributes:
        backup_cache_settings (BackupCacheSettings | None | Unset): Local backup cache settings.
            > The `null` value indicates that local backup cache is disabled.
    """

    backup_cache_settings: BackupCacheSettings | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.backup_cache_settings import BackupCacheSettings

        backup_cache_settings: dict[str, Any] | None | Unset
        if isinstance(self.backup_cache_settings, Unset):
            backup_cache_settings = UNSET
        elif isinstance(self.backup_cache_settings, BackupCacheSettings):
            backup_cache_settings = self.backup_cache_settings.to_dict()
        else:
            backup_cache_settings = self.backup_cache_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backup_cache_settings is not UNSET:
            field_dict["backupCacheSettings"] = backup_cache_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_cache_settings import BackupCacheSettings

        d = dict(src_dict)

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

        windows_cloud_repository_target = cls(
            backup_cache_settings=backup_cache_settings,
        )

        windows_cloud_repository_target.additional_properties = d
        return windows_cloud_repository_target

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
