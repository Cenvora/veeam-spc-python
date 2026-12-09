from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.windows_backup_source_backup_mode import WindowsBackupSourceBackupMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.windows_computer_level_backup_source import (
        WindowsComputerLevelBackupSource,
    )
    from ..models.windows_file_level_backup_source import WindowsFileLevelBackupSource
    from ..models.windows_volume_level_backup_source import (
        WindowsVolumeLevelBackupSource,
    )


T = TypeVar("T", bound="WindowsBackupSource")


@_attrs_define
class WindowsBackupSource:
    """
    Attributes:
        backup_mode (WindowsBackupSourceBackupMode): Backup mode.
        computer_level_options (None | Unset | WindowsComputerLevelBackupSource): Settings for entire computer backup.
        volume_level_options (None | Unset | WindowsVolumeLevelBackupSource): Settings required for the `Volume` backup
            mode.
        file_level_options (None | Unset | WindowsFileLevelBackupSource): Settings required for the `FilesFolders`
            backup mode.
    """

    backup_mode: WindowsBackupSourceBackupMode
    computer_level_options: None | Unset | WindowsComputerLevelBackupSource = UNSET
    volume_level_options: None | Unset | WindowsVolumeLevelBackupSource = UNSET
    file_level_options: None | Unset | WindowsFileLevelBackupSource = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.windows_computer_level_backup_source import (
            WindowsComputerLevelBackupSource,
        )
        from ..models.windows_file_level_backup_source import (
            WindowsFileLevelBackupSource,
        )
        from ..models.windows_volume_level_backup_source import (
            WindowsVolumeLevelBackupSource,
        )

        backup_mode = self.backup_mode.value

        computer_level_options: dict[str, Any] | None | Unset
        if isinstance(self.computer_level_options, Unset):
            computer_level_options = UNSET
        elif isinstance(self.computer_level_options, WindowsComputerLevelBackupSource):
            computer_level_options = self.computer_level_options.to_dict()
        else:
            computer_level_options = self.computer_level_options

        volume_level_options: dict[str, Any] | None | Unset
        if isinstance(self.volume_level_options, Unset):
            volume_level_options = UNSET
        elif isinstance(self.volume_level_options, WindowsVolumeLevelBackupSource):
            volume_level_options = self.volume_level_options.to_dict()
        else:
            volume_level_options = self.volume_level_options

        file_level_options: dict[str, Any] | None | Unset
        if isinstance(self.file_level_options, Unset):
            file_level_options = UNSET
        elif isinstance(self.file_level_options, WindowsFileLevelBackupSource):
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
        if computer_level_options is not UNSET:
            field_dict["computerLevelOptions"] = computer_level_options
        if volume_level_options is not UNSET:
            field_dict["volumeLevelOptions"] = volume_level_options
        if file_level_options is not UNSET:
            field_dict["fileLevelOptions"] = file_level_options

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.windows_computer_level_backup_source import (
            WindowsComputerLevelBackupSource,
        )
        from ..models.windows_file_level_backup_source import (
            WindowsFileLevelBackupSource,
        )
        from ..models.windows_volume_level_backup_source import (
            WindowsVolumeLevelBackupSource,
        )

        d = dict(src_dict)
        backup_mode = WindowsBackupSourceBackupMode(d.pop("backupMode"))

        def _parse_computer_level_options(
            data: object,
        ) -> None | Unset | WindowsComputerLevelBackupSource:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                computer_level_options_type_0 = (
                    WindowsComputerLevelBackupSource.from_dict(data)
                )

                return computer_level_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsComputerLevelBackupSource, data)

        computer_level_options = _parse_computer_level_options(
            d.pop("computerLevelOptions", UNSET)
        )

        def _parse_volume_level_options(
            data: object,
        ) -> None | Unset | WindowsVolumeLevelBackupSource:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                volume_level_options_type_0 = WindowsVolumeLevelBackupSource.from_dict(
                    data
                )

                return volume_level_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsVolumeLevelBackupSource, data)

        volume_level_options = _parse_volume_level_options(
            d.pop("volumeLevelOptions", UNSET)
        )

        def _parse_file_level_options(
            data: object,
        ) -> None | Unset | WindowsFileLevelBackupSource:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                file_level_options_type_0 = WindowsFileLevelBackupSource.from_dict(data)

                return file_level_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsFileLevelBackupSource, data)

        file_level_options = _parse_file_level_options(d.pop("fileLevelOptions", UNSET))

        windows_backup_source = cls(
            backup_mode=backup_mode,
            computer_level_options=computer_level_options,
            volume_level_options=volume_level_options,
            file_level_options=file_level_options,
        )

        windows_backup_source.additional_properties = d
        return windows_backup_source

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
