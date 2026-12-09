from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.linux_backup_source_backup_mode import LinuxBackupSourceBackupMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.linux_file_level_backup_source import LinuxFileLevelBackupSource
    from ..models.linux_volume_level_backup_source import LinuxVolumeLevelBackupSource


T = TypeVar("T", bound="LinuxBackupSource")


@_attrs_define
class LinuxBackupSource:
    """
    Attributes:
        backup_mode (LinuxBackupSourceBackupMode): Backup mode.
        volume_level_options (LinuxVolumeLevelBackupSource | None | Unset): Settings required for the `Volume` backup
            mode.
        file_level_options (LinuxFileLevelBackupSource | None | Unset): Settings required for the `FilesFolders` backup
            mode.
    """

    backup_mode: LinuxBackupSourceBackupMode
    volume_level_options: LinuxVolumeLevelBackupSource | None | Unset = UNSET
    file_level_options: LinuxFileLevelBackupSource | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.linux_file_level_backup_source import LinuxFileLevelBackupSource
        from ..models.linux_volume_level_backup_source import (
            LinuxVolumeLevelBackupSource,
        )

        backup_mode = self.backup_mode.value

        volume_level_options: dict[str, Any] | None | Unset
        if isinstance(self.volume_level_options, Unset):
            volume_level_options = UNSET
        elif isinstance(self.volume_level_options, LinuxVolumeLevelBackupSource):
            volume_level_options = self.volume_level_options.to_dict()
        else:
            volume_level_options = self.volume_level_options

        file_level_options: dict[str, Any] | None | Unset
        if isinstance(self.file_level_options, Unset):
            file_level_options = UNSET
        elif isinstance(self.file_level_options, LinuxFileLevelBackupSource):
            file_level_options = self.file_level_options.to_dict()
        else:
            file_level_options = self.file_level_options

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "backupMode": backup_mode,
            }
        )
        if volume_level_options is not UNSET:
            field_dict["volumeLevelOptions"] = volume_level_options
        if file_level_options is not UNSET:
            field_dict["fileLevelOptions"] = file_level_options

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.linux_file_level_backup_source import LinuxFileLevelBackupSource
        from ..models.linux_volume_level_backup_source import (
            LinuxVolumeLevelBackupSource,
        )

        d = dict(src_dict)
        backup_mode = LinuxBackupSourceBackupMode(d.pop("backupMode"))

        def _parse_volume_level_options(
            data: object,
        ) -> LinuxVolumeLevelBackupSource | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                volume_level_options_type_0 = LinuxVolumeLevelBackupSource.from_dict(
                    data
                )

                return volume_level_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxVolumeLevelBackupSource | None | Unset, data)

        volume_level_options = _parse_volume_level_options(
            d.pop("volumeLevelOptions", UNSET)
        )

        def _parse_file_level_options(
            data: object,
        ) -> LinuxFileLevelBackupSource | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                file_level_options_type_0 = LinuxFileLevelBackupSource.from_dict(data)

                return file_level_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxFileLevelBackupSource | None | Unset, data)

        file_level_options = _parse_file_level_options(d.pop("fileLevelOptions", UNSET))

        linux_backup_source = cls(
            backup_mode=backup_mode,
            volume_level_options=volume_level_options,
            file_level_options=file_level_options,
        )

        linux_backup_source.additional_properties = d
        return linux_backup_source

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
