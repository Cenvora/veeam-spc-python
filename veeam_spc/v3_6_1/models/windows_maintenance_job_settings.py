from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.monthly_or_weekly_schedule_settings import (
        MonthlyOrWeeklyScheduleSettings,
    )
    from ..models.windows_full_backup_file_maintenance_settings import (
        WindowsFullBackupFileMaintenanceSettings,
    )


T = TypeVar("T", bound="WindowsMaintenanceJobSettings")


@_attrs_define
class WindowsMaintenanceJobSettings:
    """
    Attributes:
        backup_health_check_settings (MonthlyOrWeeklyScheduleSettings | None | Unset): Scheduling settings for periodic
            health checks of the latest restore points.
            > The `null` value indicates that health checks are disabled.
        full_backup_file_maintenance_settings (None | Unset | WindowsFullBackupFileMaintenanceSettings): Full backup
            file maintenance settings
            > The `null` value indicates that maintenance of full backup files is disabled.
        full_health_check (bool | Unset): Indicates whether a full health check is enabled for an object storage.
            Default: False.
    """

    backup_health_check_settings: MonthlyOrWeeklyScheduleSettings | None | Unset = UNSET
    full_backup_file_maintenance_settings: (
        None | Unset | WindowsFullBackupFileMaintenanceSettings
    ) = UNSET
    full_health_check: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.monthly_or_weekly_schedule_settings import (
            MonthlyOrWeeklyScheduleSettings,
        )
        from ..models.windows_full_backup_file_maintenance_settings import (
            WindowsFullBackupFileMaintenanceSettings,
        )

        backup_health_check_settings: dict[str, Any] | None | Unset
        if isinstance(self.backup_health_check_settings, Unset):
            backup_health_check_settings = UNSET
        elif isinstance(
            self.backup_health_check_settings, MonthlyOrWeeklyScheduleSettings
        ):
            backup_health_check_settings = self.backup_health_check_settings.to_dict()
        else:
            backup_health_check_settings = self.backup_health_check_settings

        full_backup_file_maintenance_settings: dict[str, Any] | None | Unset
        if isinstance(self.full_backup_file_maintenance_settings, Unset):
            full_backup_file_maintenance_settings = UNSET
        elif isinstance(
            self.full_backup_file_maintenance_settings,
            WindowsFullBackupFileMaintenanceSettings,
        ):
            full_backup_file_maintenance_settings = (
                self.full_backup_file_maintenance_settings.to_dict()
            )
        else:
            full_backup_file_maintenance_settings = (
                self.full_backup_file_maintenance_settings
            )

        full_health_check = self.full_health_check

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backup_health_check_settings is not UNSET:
            field_dict["backupHealthCheckSettings"] = backup_health_check_settings
        if full_backup_file_maintenance_settings is not UNSET:
            field_dict["fullBackupFileMaintenanceSettings"] = (
                full_backup_file_maintenance_settings
            )
        if full_health_check is not UNSET:
            field_dict["fullHealthCheck"] = full_health_check

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.monthly_or_weekly_schedule_settings import (
            MonthlyOrWeeklyScheduleSettings,
        )
        from ..models.windows_full_backup_file_maintenance_settings import (
            WindowsFullBackupFileMaintenanceSettings,
        )

        d = dict(src_dict)

        def _parse_backup_health_check_settings(
            data: object,
        ) -> MonthlyOrWeeklyScheduleSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backup_health_check_settings_type_0 = (
                    MonthlyOrWeeklyScheduleSettings.from_dict(data)
                )

                return backup_health_check_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MonthlyOrWeeklyScheduleSettings | None | Unset, data)

        backup_health_check_settings = _parse_backup_health_check_settings(
            d.pop("backupHealthCheckSettings", UNSET)
        )

        def _parse_full_backup_file_maintenance_settings(
            data: object,
        ) -> None | Unset | WindowsFullBackupFileMaintenanceSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                full_backup_file_maintenance_settings_type_0 = (
                    WindowsFullBackupFileMaintenanceSettings.from_dict(data)
                )

                return full_backup_file_maintenance_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsFullBackupFileMaintenanceSettings, data)

        full_backup_file_maintenance_settings = (
            _parse_full_backup_file_maintenance_settings(
                d.pop("fullBackupFileMaintenanceSettings", UNSET)
            )
        )

        full_health_check = d.pop("fullHealthCheck", UNSET)

        windows_maintenance_job_settings = cls(
            backup_health_check_settings=backup_health_check_settings,
            full_backup_file_maintenance_settings=full_backup_file_maintenance_settings,
            full_health_check=full_health_check,
        )

        windows_maintenance_job_settings.additional_properties = d
        return windows_maintenance_job_settings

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
