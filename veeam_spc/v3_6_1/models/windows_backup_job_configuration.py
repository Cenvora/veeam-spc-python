from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.windows_advanced_job_settings import WindowsAdvancedJobSettings
    from ..models.windows_backup_source import WindowsBackupSource
    from ..models.windows_backup_target import WindowsBackupTarget
    from ..models.windows_gfs_retention_settings import WindowsGfsRetentionSettings
    from ..models.windows_server_mode_job_settings import WindowsServerModeJobSettings
    from ..models.windows_workstation_mode_job_settings import (
        WindowsWorkstationModeJobSettings,
    )


T = TypeVar("T", bound="WindowsBackupJobConfiguration")


@_attrs_define
class WindowsBackupJobConfiguration:
    """
    Attributes:
        backup_source (WindowsBackupSource):
        backup_target (WindowsBackupTarget):
        server_mode_settings (None | Unset | WindowsServerModeJobSettings): Settings required for the Server operation
            mode.
        workstation_mode_settings (None | Unset | WindowsWorkstationModeJobSettings): Settings required for the
            Workstation operation mode.
        advanced_settings (WindowsAdvancedJobSettings | Unset):
        gfs_retention_settings (None | Unset | WindowsGfsRetentionSettings): GFS retention policy settings for the
            backup job.
            > The null value indicates that GFS retention is disabled. <br>
            > Available only to Veeam Agent for Microsoft Windows starting from version 5.0.'
    """

    backup_source: WindowsBackupSource
    backup_target: WindowsBackupTarget
    server_mode_settings: None | Unset | WindowsServerModeJobSettings = UNSET
    workstation_mode_settings: None | Unset | WindowsWorkstationModeJobSettings = UNSET
    advanced_settings: WindowsAdvancedJobSettings | Unset = UNSET
    gfs_retention_settings: None | Unset | WindowsGfsRetentionSettings = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.windows_gfs_retention_settings import WindowsGfsRetentionSettings
        from ..models.windows_server_mode_job_settings import (
            WindowsServerModeJobSettings,
        )
        from ..models.windows_workstation_mode_job_settings import (
            WindowsWorkstationModeJobSettings,
        )

        backup_source = self.backup_source.to_dict()

        backup_target = self.backup_target.to_dict()

        server_mode_settings: dict[str, Any] | None | Unset
        if isinstance(self.server_mode_settings, Unset):
            server_mode_settings = UNSET
        elif isinstance(self.server_mode_settings, WindowsServerModeJobSettings):
            server_mode_settings = self.server_mode_settings.to_dict()
        else:
            server_mode_settings = self.server_mode_settings

        workstation_mode_settings: dict[str, Any] | None | Unset
        if isinstance(self.workstation_mode_settings, Unset):
            workstation_mode_settings = UNSET
        elif isinstance(
            self.workstation_mode_settings, WindowsWorkstationModeJobSettings
        ):
            workstation_mode_settings = self.workstation_mode_settings.to_dict()
        else:
            workstation_mode_settings = self.workstation_mode_settings

        advanced_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.advanced_settings, Unset):
            advanced_settings = self.advanced_settings.to_dict()

        gfs_retention_settings: dict[str, Any] | None | Unset
        if isinstance(self.gfs_retention_settings, Unset):
            gfs_retention_settings = UNSET
        elif isinstance(self.gfs_retention_settings, WindowsGfsRetentionSettings):
            gfs_retention_settings = self.gfs_retention_settings.to_dict()
        else:
            gfs_retention_settings = self.gfs_retention_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "backupSource": backup_source,
                "backupTarget": backup_target,
            }
        )
        if server_mode_settings is not UNSET:
            field_dict["serverModeSettings"] = server_mode_settings
        if workstation_mode_settings is not UNSET:
            field_dict["workstationModeSettings"] = workstation_mode_settings
        if advanced_settings is not UNSET:
            field_dict["advancedSettings"] = advanced_settings
        if gfs_retention_settings is not UNSET:
            field_dict["gfsRetentionSettings"] = gfs_retention_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.windows_advanced_job_settings import WindowsAdvancedJobSettings
        from ..models.windows_backup_source import WindowsBackupSource
        from ..models.windows_backup_target import WindowsBackupTarget
        from ..models.windows_gfs_retention_settings import WindowsGfsRetentionSettings
        from ..models.windows_server_mode_job_settings import (
            WindowsServerModeJobSettings,
        )
        from ..models.windows_workstation_mode_job_settings import (
            WindowsWorkstationModeJobSettings,
        )

        d = dict(src_dict)
        backup_source = WindowsBackupSource.from_dict(d.pop("backupSource"))

        backup_target = WindowsBackupTarget.from_dict(d.pop("backupTarget"))

        def _parse_server_mode_settings(
            data: object,
        ) -> None | Unset | WindowsServerModeJobSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                server_mode_settings_type_0 = WindowsServerModeJobSettings.from_dict(
                    data
                )

                return server_mode_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsServerModeJobSettings, data)

        server_mode_settings = _parse_server_mode_settings(
            d.pop("serverModeSettings", UNSET)
        )

        def _parse_workstation_mode_settings(
            data: object,
        ) -> None | Unset | WindowsWorkstationModeJobSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                workstation_mode_settings_type_0 = (
                    WindowsWorkstationModeJobSettings.from_dict(data)
                )

                return workstation_mode_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsWorkstationModeJobSettings, data)

        workstation_mode_settings = _parse_workstation_mode_settings(
            d.pop("workstationModeSettings", UNSET)
        )

        _advanced_settings = d.pop("advancedSettings", UNSET)
        advanced_settings: WindowsAdvancedJobSettings | Unset
        if isinstance(_advanced_settings, Unset):
            advanced_settings = UNSET
        else:
            advanced_settings = WindowsAdvancedJobSettings.from_dict(_advanced_settings)

        def _parse_gfs_retention_settings(
            data: object,
        ) -> None | Unset | WindowsGfsRetentionSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gfs_retention_settings_type_0 = WindowsGfsRetentionSettings.from_dict(
                    data
                )

                return gfs_retention_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsGfsRetentionSettings, data)

        gfs_retention_settings = _parse_gfs_retention_settings(
            d.pop("gfsRetentionSettings", UNSET)
        )

        windows_backup_job_configuration = cls(
            backup_source=backup_source,
            backup_target=backup_target,
            server_mode_settings=server_mode_settings,
            workstation_mode_settings=workstation_mode_settings,
            advanced_settings=advanced_settings,
            gfs_retention_settings=gfs_retention_settings,
        )

        windows_backup_job_configuration.additional_properties = d
        return windows_backup_job_configuration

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
