from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.windows_advanced_schedule_settings import (
        WindowsAdvancedScheduleSettings,
    )
    from ..models.windows_backup_storage import WindowsBackupStorage
    from ..models.windows_maintenance_job_settings import WindowsMaintenanceJobSettings


T = TypeVar("T", bound="WindowsAdvancedJobSettings")


@_attrs_define
class WindowsAdvancedJobSettings:
    """
    Attributes:
        backup_storage (WindowsBackupStorage | Unset):
        schedule_settings (None | Unset | WindowsAdvancedScheduleSettings): Scheduling settings for a backup chain
            created with a backup job.
        maintenance_settings (None | Unset | WindowsMaintenanceJobSettings): Maintenance settings for a backup chain
            created with the backup job.
    """

    backup_storage: WindowsBackupStorage | Unset = UNSET
    schedule_settings: None | Unset | WindowsAdvancedScheduleSettings = UNSET
    maintenance_settings: None | Unset | WindowsMaintenanceJobSettings = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.windows_advanced_schedule_settings import (
            WindowsAdvancedScheduleSettings,
        )
        from ..models.windows_maintenance_job_settings import (
            WindowsMaintenanceJobSettings,
        )

        backup_storage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.backup_storage, Unset):
            backup_storage = self.backup_storage.to_dict()

        schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.schedule_settings, Unset):
            schedule_settings = UNSET
        elif isinstance(self.schedule_settings, WindowsAdvancedScheduleSettings):
            schedule_settings = self.schedule_settings.to_dict()
        else:
            schedule_settings = self.schedule_settings

        maintenance_settings: dict[str, Any] | None | Unset
        if isinstance(self.maintenance_settings, Unset):
            maintenance_settings = UNSET
        elif isinstance(self.maintenance_settings, WindowsMaintenanceJobSettings):
            maintenance_settings = self.maintenance_settings.to_dict()
        else:
            maintenance_settings = self.maintenance_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backup_storage is not UNSET:
            field_dict["backupStorage"] = backup_storage
        if schedule_settings is not UNSET:
            field_dict["scheduleSettings"] = schedule_settings
        if maintenance_settings is not UNSET:
            field_dict["maintenanceSettings"] = maintenance_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.windows_advanced_schedule_settings import (
            WindowsAdvancedScheduleSettings,
        )
        from ..models.windows_backup_storage import WindowsBackupStorage
        from ..models.windows_maintenance_job_settings import (
            WindowsMaintenanceJobSettings,
        )

        d = dict(src_dict)
        _backup_storage = d.pop("backupStorage", UNSET)
        backup_storage: WindowsBackupStorage | Unset
        if isinstance(_backup_storage, Unset):
            backup_storage = UNSET
        else:
            backup_storage = WindowsBackupStorage.from_dict(_backup_storage)

        def _parse_schedule_settings(
            data: object,
        ) -> None | Unset | WindowsAdvancedScheduleSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schedule_settings_type_0 = WindowsAdvancedScheduleSettings.from_dict(
                    data
                )

                return schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsAdvancedScheduleSettings, data)

        schedule_settings = _parse_schedule_settings(d.pop("scheduleSettings", UNSET))

        def _parse_maintenance_settings(
            data: object,
        ) -> None | Unset | WindowsMaintenanceJobSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                maintenance_settings_type_0 = WindowsMaintenanceJobSettings.from_dict(
                    data
                )

                return maintenance_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsMaintenanceJobSettings, data)

        maintenance_settings = _parse_maintenance_settings(
            d.pop("maintenanceSettings", UNSET)
        )

        windows_advanced_job_settings = cls(
            backup_storage=backup_storage,
            schedule_settings=schedule_settings,
            maintenance_settings=maintenance_settings,
        )

        windows_advanced_job_settings.additional_properties = d
        return windows_advanced_job_settings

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
