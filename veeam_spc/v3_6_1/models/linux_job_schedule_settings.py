from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.linux_job_schedule_settings_schedule_type import (
    LinuxJobScheduleSettingsScheduleType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.linux_active_full_settings import LinuxActiveFullSettings
    from ..models.linux_backup_health_check_schedule_settings import (
        LinuxBackupHealthCheckScheduleSettings,
    )
    from ..models.linux_daily_schedule_settings import LinuxDailyScheduleSettings
    from ..models.linux_monthly_schedule_settings_with_time import (
        LinuxMonthlyScheduleSettingsWithTime,
    )
    from ..models.linux_periodically_schedule_settings import (
        LinuxPeriodicallyScheduleSettings,
    )
    from ..models.linux_schedule_retry_settings import LinuxScheduleRetrySettings
    from ..models.linux_synthetic_full_settings import LinuxSyntheticFullSettings


T = TypeVar("T", bound="LinuxJobScheduleSettings")


@_attrs_define
class LinuxJobScheduleSettings:
    """
    Attributes:
        schedule_type (LinuxJobScheduleSettingsScheduleType | Unset): Type of periodicity. Default:
            LinuxJobScheduleSettingsScheduleType.NOTSCHEDULED.
        daily_schedule_settings (LinuxDailyScheduleSettings | None | Unset): Scheduling settings required for a daily
            running job.
        monthly_schedule_settings (LinuxMonthlyScheduleSettingsWithTime | None | Unset): Scheduling settings required
            for a monthly running job.
        periodically_schedule_settings (LinuxPeriodicallyScheduleSettings | None | Unset): Scheduling settings required
            to run a job repeatedly throughout a day.
        active_full_settings (LinuxActiveFullSettings | None | Unset): Scheduling settings for periodically created
            active full backups.
            > The `null` value indicates that periodic creation of active full backups is disabled.'
        retry_settings (LinuxScheduleRetrySettings | None | Unset): Automatic retry settings.
        backup_health_check_schedule_settings (LinuxBackupHealthCheckScheduleSettings | None | Unset): Backup files
            health check settings.
            > The `null` value indicates that health checks are disabled.
        synthetic_full_settings (LinuxSyntheticFullSettings | None | Unset): Scheduling settings for periodically
            created synthetic full backups.
            > The `null` value indicates that periodic creation of synthetic full backups is disabled.'
    """

    schedule_type: LinuxJobScheduleSettingsScheduleType | Unset = (
        LinuxJobScheduleSettingsScheduleType.NOTSCHEDULED
    )
    daily_schedule_settings: LinuxDailyScheduleSettings | None | Unset = UNSET
    monthly_schedule_settings: LinuxMonthlyScheduleSettingsWithTime | None | Unset = (
        UNSET
    )
    periodically_schedule_settings: LinuxPeriodicallyScheduleSettings | None | Unset = (
        UNSET
    )
    active_full_settings: LinuxActiveFullSettings | None | Unset = UNSET
    retry_settings: LinuxScheduleRetrySettings | None | Unset = UNSET
    backup_health_check_schedule_settings: (
        LinuxBackupHealthCheckScheduleSettings | None | Unset
    ) = UNSET
    synthetic_full_settings: LinuxSyntheticFullSettings | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.linux_active_full_settings import LinuxActiveFullSettings
        from ..models.linux_backup_health_check_schedule_settings import (
            LinuxBackupHealthCheckScheduleSettings,
        )
        from ..models.linux_daily_schedule_settings import LinuxDailyScheduleSettings
        from ..models.linux_monthly_schedule_settings_with_time import (
            LinuxMonthlyScheduleSettingsWithTime,
        )
        from ..models.linux_periodically_schedule_settings import (
            LinuxPeriodicallyScheduleSettings,
        )
        from ..models.linux_schedule_retry_settings import LinuxScheduleRetrySettings
        from ..models.linux_synthetic_full_settings import LinuxSyntheticFullSettings

        schedule_type: str | Unset = UNSET
        if not isinstance(self.schedule_type, Unset):
            schedule_type = self.schedule_type.value

        daily_schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.daily_schedule_settings, Unset):
            daily_schedule_settings = UNSET
        elif isinstance(self.daily_schedule_settings, LinuxDailyScheduleSettings):
            daily_schedule_settings = self.daily_schedule_settings.to_dict()
        else:
            daily_schedule_settings = self.daily_schedule_settings

        monthly_schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.monthly_schedule_settings, Unset):
            monthly_schedule_settings = UNSET
        elif isinstance(
            self.monthly_schedule_settings, LinuxMonthlyScheduleSettingsWithTime
        ):
            monthly_schedule_settings = self.monthly_schedule_settings.to_dict()
        else:
            monthly_schedule_settings = self.monthly_schedule_settings

        periodically_schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.periodically_schedule_settings, Unset):
            periodically_schedule_settings = UNSET
        elif isinstance(
            self.periodically_schedule_settings, LinuxPeriodicallyScheduleSettings
        ):
            periodically_schedule_settings = (
                self.periodically_schedule_settings.to_dict()
            )
        else:
            periodically_schedule_settings = self.periodically_schedule_settings

        active_full_settings: dict[str, Any] | None | Unset
        if isinstance(self.active_full_settings, Unset):
            active_full_settings = UNSET
        elif isinstance(self.active_full_settings, LinuxActiveFullSettings):
            active_full_settings = self.active_full_settings.to_dict()
        else:
            active_full_settings = self.active_full_settings

        retry_settings: dict[str, Any] | None | Unset
        if isinstance(self.retry_settings, Unset):
            retry_settings = UNSET
        elif isinstance(self.retry_settings, LinuxScheduleRetrySettings):
            retry_settings = self.retry_settings.to_dict()
        else:
            retry_settings = self.retry_settings

        backup_health_check_schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.backup_health_check_schedule_settings, Unset):
            backup_health_check_schedule_settings = UNSET
        elif isinstance(
            self.backup_health_check_schedule_settings,
            LinuxBackupHealthCheckScheduleSettings,
        ):
            backup_health_check_schedule_settings = (
                self.backup_health_check_schedule_settings.to_dict()
            )
        else:
            backup_health_check_schedule_settings = (
                self.backup_health_check_schedule_settings
            )

        synthetic_full_settings: dict[str, Any] | None | Unset
        if isinstance(self.synthetic_full_settings, Unset):
            synthetic_full_settings = UNSET
        elif isinstance(self.synthetic_full_settings, LinuxSyntheticFullSettings):
            synthetic_full_settings = self.synthetic_full_settings.to_dict()
        else:
            synthetic_full_settings = self.synthetic_full_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if schedule_type is not UNSET:
            field_dict["scheduleType"] = schedule_type
        if daily_schedule_settings is not UNSET:
            field_dict["dailyScheduleSettings"] = daily_schedule_settings
        if monthly_schedule_settings is not UNSET:
            field_dict["monthlyScheduleSettings"] = monthly_schedule_settings
        if periodically_schedule_settings is not UNSET:
            field_dict["periodicallyScheduleSettings"] = periodically_schedule_settings
        if active_full_settings is not UNSET:
            field_dict["activeFullSettings"] = active_full_settings
        if retry_settings is not UNSET:
            field_dict["retrySettings"] = retry_settings
        if backup_health_check_schedule_settings is not UNSET:
            field_dict["backupHealthCheckScheduleSettings"] = (
                backup_health_check_schedule_settings
            )
        if synthetic_full_settings is not UNSET:
            field_dict["syntheticFullSettings"] = synthetic_full_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.linux_active_full_settings import LinuxActiveFullSettings
        from ..models.linux_backup_health_check_schedule_settings import (
            LinuxBackupHealthCheckScheduleSettings,
        )
        from ..models.linux_daily_schedule_settings import LinuxDailyScheduleSettings
        from ..models.linux_monthly_schedule_settings_with_time import (
            LinuxMonthlyScheduleSettingsWithTime,
        )
        from ..models.linux_periodically_schedule_settings import (
            LinuxPeriodicallyScheduleSettings,
        )
        from ..models.linux_schedule_retry_settings import LinuxScheduleRetrySettings
        from ..models.linux_synthetic_full_settings import LinuxSyntheticFullSettings

        d = dict(src_dict)
        _schedule_type = d.pop("scheduleType", UNSET)
        schedule_type: LinuxJobScheduleSettingsScheduleType | Unset
        if isinstance(_schedule_type, Unset):
            schedule_type = UNSET
        else:
            schedule_type = LinuxJobScheduleSettingsScheduleType(_schedule_type)

        def _parse_daily_schedule_settings(
            data: object,
        ) -> LinuxDailyScheduleSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                daily_schedule_settings_type_0 = LinuxDailyScheduleSettings.from_dict(
                    data
                )

                return daily_schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxDailyScheduleSettings | None | Unset, data)

        daily_schedule_settings = _parse_daily_schedule_settings(
            d.pop("dailyScheduleSettings", UNSET)
        )

        def _parse_monthly_schedule_settings(
            data: object,
        ) -> LinuxMonthlyScheduleSettingsWithTime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                monthly_schedule_settings_type_0 = (
                    LinuxMonthlyScheduleSettingsWithTime.from_dict(data)
                )

                return monthly_schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxMonthlyScheduleSettingsWithTime | None | Unset, data)

        monthly_schedule_settings = _parse_monthly_schedule_settings(
            d.pop("monthlyScheduleSettings", UNSET)
        )

        def _parse_periodically_schedule_settings(
            data: object,
        ) -> LinuxPeriodicallyScheduleSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                periodically_schedule_settings_type_0 = (
                    LinuxPeriodicallyScheduleSettings.from_dict(data)
                )

                return periodically_schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxPeriodicallyScheduleSettings | None | Unset, data)

        periodically_schedule_settings = _parse_periodically_schedule_settings(
            d.pop("periodicallyScheduleSettings", UNSET)
        )

        def _parse_active_full_settings(
            data: object,
        ) -> LinuxActiveFullSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                active_full_settings_type_0 = LinuxActiveFullSettings.from_dict(data)

                return active_full_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxActiveFullSettings | None | Unset, data)

        active_full_settings = _parse_active_full_settings(
            d.pop("activeFullSettings", UNSET)
        )

        def _parse_retry_settings(
            data: object,
        ) -> LinuxScheduleRetrySettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                retry_settings_type_0 = LinuxScheduleRetrySettings.from_dict(data)

                return retry_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxScheduleRetrySettings | None | Unset, data)

        retry_settings = _parse_retry_settings(d.pop("retrySettings", UNSET))

        def _parse_backup_health_check_schedule_settings(
            data: object,
        ) -> LinuxBackupHealthCheckScheduleSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backup_health_check_schedule_settings_type_0 = (
                    LinuxBackupHealthCheckScheduleSettings.from_dict(data)
                )

                return backup_health_check_schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxBackupHealthCheckScheduleSettings | None | Unset, data)

        backup_health_check_schedule_settings = (
            _parse_backup_health_check_schedule_settings(
                d.pop("backupHealthCheckScheduleSettings", UNSET)
            )
        )

        def _parse_synthetic_full_settings(
            data: object,
        ) -> LinuxSyntheticFullSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                synthetic_full_settings_type_0 = LinuxSyntheticFullSettings.from_dict(
                    data
                )

                return synthetic_full_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxSyntheticFullSettings | None | Unset, data)

        synthetic_full_settings = _parse_synthetic_full_settings(
            d.pop("syntheticFullSettings", UNSET)
        )

        linux_job_schedule_settings = cls(
            schedule_type=schedule_type,
            daily_schedule_settings=daily_schedule_settings,
            monthly_schedule_settings=monthly_schedule_settings,
            periodically_schedule_settings=periodically_schedule_settings,
            active_full_settings=active_full_settings,
            retry_settings=retry_settings,
            backup_health_check_schedule_settings=backup_health_check_schedule_settings,
            synthetic_full_settings=synthetic_full_settings,
        )

        linux_job_schedule_settings.additional_properties = d
        return linux_job_schedule_settings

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
