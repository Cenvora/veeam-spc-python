from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.mac_job_schedule_settings_schedule_type import (
    MacJobScheduleSettingsScheduleType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mac_active_full_settings import MacActiveFullSettings
    from ..models.mac_backup_health_check_schedule_settings import (
        MacBackupHealthCheckScheduleSettings,
    )
    from ..models.mac_daily_schedule_settings import MacDailyScheduleSettings
    from ..models.mac_monthly_schedule_settings import MacMonthlyScheduleSettings
    from ..models.mac_periodically_schedule_settings import (
        MacPeriodicallyScheduleSettings,
    )
    from ..models.mac_schedule_retry_settings import MacScheduleRetrySettings
    from ..models.mac_synthetic_full_settings import MacSyntheticFullSettings


T = TypeVar("T", bound="MacJobScheduleSettings")


@_attrs_define
class MacJobScheduleSettings:
    """
    Attributes:
        schedule_type (MacJobScheduleSettingsScheduleType | Unset): Type of job periodicity. Default:
            MacJobScheduleSettingsScheduleType.NOTSCHEDULED.
        daily_schedule_settings (MacDailyScheduleSettings | None | Unset): Scheduling settings required for a daily
            running job.
        monthly_schedule_settings (MacMonthlyScheduleSettings | None | Unset): Scheduling settings required for a
            monthly running job.
        periodically_schedule_settings (MacPeriodicallyScheduleSettings | None | Unset): Scheduling settings required to
            run a job repeatedly throughout a day.
        active_full_settings (MacActiveFullSettings | None | Unset): Scheduling settings for periodically created active
            full backups.
            > The `null` value indicates that periodic creation of active full backups is disabled.'
        retry_settings (MacScheduleRetrySettings | None | Unset): Automatic retry settings.
        backup_health_check_schedule_settings (MacBackupHealthCheckScheduleSettings | None | Unset): Scheduling settings
            for backup file health checks.
            > The `null` value indicates that health checks are disabled.
        synthetic_full_settings (MacSyntheticFullSettings | None | Unset): Scheduling settings for periodically created
            synthetic full backups.
            > The `null` value indicates that periodic creation of synthetic full backups is disabled.'
    """

    schedule_type: MacJobScheduleSettingsScheduleType | Unset = (
        MacJobScheduleSettingsScheduleType.NOTSCHEDULED
    )
    daily_schedule_settings: MacDailyScheduleSettings | None | Unset = UNSET
    monthly_schedule_settings: MacMonthlyScheduleSettings | None | Unset = UNSET
    periodically_schedule_settings: MacPeriodicallyScheduleSettings | None | Unset = (
        UNSET
    )
    active_full_settings: MacActiveFullSettings | None | Unset = UNSET
    retry_settings: MacScheduleRetrySettings | None | Unset = UNSET
    backup_health_check_schedule_settings: (
        MacBackupHealthCheckScheduleSettings | None | Unset
    ) = UNSET
    synthetic_full_settings: MacSyntheticFullSettings | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.mac_active_full_settings import MacActiveFullSettings
        from ..models.mac_backup_health_check_schedule_settings import (
            MacBackupHealthCheckScheduleSettings,
        )
        from ..models.mac_daily_schedule_settings import MacDailyScheduleSettings
        from ..models.mac_monthly_schedule_settings import MacMonthlyScheduleSettings
        from ..models.mac_periodically_schedule_settings import (
            MacPeriodicallyScheduleSettings,
        )
        from ..models.mac_schedule_retry_settings import MacScheduleRetrySettings
        from ..models.mac_synthetic_full_settings import MacSyntheticFullSettings

        schedule_type: str | Unset = UNSET
        if not isinstance(self.schedule_type, Unset):
            schedule_type = self.schedule_type.value

        daily_schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.daily_schedule_settings, Unset):
            daily_schedule_settings = UNSET
        elif isinstance(self.daily_schedule_settings, MacDailyScheduleSettings):
            daily_schedule_settings = self.daily_schedule_settings.to_dict()
        else:
            daily_schedule_settings = self.daily_schedule_settings

        monthly_schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.monthly_schedule_settings, Unset):
            monthly_schedule_settings = UNSET
        elif isinstance(self.monthly_schedule_settings, MacMonthlyScheduleSettings):
            monthly_schedule_settings = self.monthly_schedule_settings.to_dict()
        else:
            monthly_schedule_settings = self.monthly_schedule_settings

        periodically_schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.periodically_schedule_settings, Unset):
            periodically_schedule_settings = UNSET
        elif isinstance(
            self.periodically_schedule_settings, MacPeriodicallyScheduleSettings
        ):
            periodically_schedule_settings = (
                self.periodically_schedule_settings.to_dict()
            )
        else:
            periodically_schedule_settings = self.periodically_schedule_settings

        active_full_settings: dict[str, Any] | None | Unset
        if isinstance(self.active_full_settings, Unset):
            active_full_settings = UNSET
        elif isinstance(self.active_full_settings, MacActiveFullSettings):
            active_full_settings = self.active_full_settings.to_dict()
        else:
            active_full_settings = self.active_full_settings

        retry_settings: dict[str, Any] | None | Unset
        if isinstance(self.retry_settings, Unset):
            retry_settings = UNSET
        elif isinstance(self.retry_settings, MacScheduleRetrySettings):
            retry_settings = self.retry_settings.to_dict()
        else:
            retry_settings = self.retry_settings

        backup_health_check_schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.backup_health_check_schedule_settings, Unset):
            backup_health_check_schedule_settings = UNSET
        elif isinstance(
            self.backup_health_check_schedule_settings,
            MacBackupHealthCheckScheduleSettings,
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
        elif isinstance(self.synthetic_full_settings, MacSyntheticFullSettings):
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
        from ..models.mac_active_full_settings import MacActiveFullSettings
        from ..models.mac_backup_health_check_schedule_settings import (
            MacBackupHealthCheckScheduleSettings,
        )
        from ..models.mac_daily_schedule_settings import MacDailyScheduleSettings
        from ..models.mac_monthly_schedule_settings import MacMonthlyScheduleSettings
        from ..models.mac_periodically_schedule_settings import (
            MacPeriodicallyScheduleSettings,
        )
        from ..models.mac_schedule_retry_settings import MacScheduleRetrySettings
        from ..models.mac_synthetic_full_settings import MacSyntheticFullSettings

        d = dict(src_dict)
        _schedule_type = d.pop("scheduleType", UNSET)
        schedule_type: MacJobScheduleSettingsScheduleType | Unset
        if isinstance(_schedule_type, Unset):
            schedule_type = UNSET
        else:
            schedule_type = MacJobScheduleSettingsScheduleType(_schedule_type)

        def _parse_daily_schedule_settings(
            data: object,
        ) -> MacDailyScheduleSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                daily_schedule_settings_type_0 = MacDailyScheduleSettings.from_dict(
                    data
                )

                return daily_schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MacDailyScheduleSettings | None | Unset, data)

        daily_schedule_settings = _parse_daily_schedule_settings(
            d.pop("dailyScheduleSettings", UNSET)
        )

        def _parse_monthly_schedule_settings(
            data: object,
        ) -> MacMonthlyScheduleSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                monthly_schedule_settings_type_0 = MacMonthlyScheduleSettings.from_dict(
                    data
                )

                return monthly_schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MacMonthlyScheduleSettings | None | Unset, data)

        monthly_schedule_settings = _parse_monthly_schedule_settings(
            d.pop("monthlyScheduleSettings", UNSET)
        )

        def _parse_periodically_schedule_settings(
            data: object,
        ) -> MacPeriodicallyScheduleSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                periodically_schedule_settings_type_0 = (
                    MacPeriodicallyScheduleSettings.from_dict(data)
                )

                return periodically_schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MacPeriodicallyScheduleSettings | None | Unset, data)

        periodically_schedule_settings = _parse_periodically_schedule_settings(
            d.pop("periodicallyScheduleSettings", UNSET)
        )

        def _parse_active_full_settings(
            data: object,
        ) -> MacActiveFullSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                active_full_settings_type_0 = MacActiveFullSettings.from_dict(data)

                return active_full_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MacActiveFullSettings | None | Unset, data)

        active_full_settings = _parse_active_full_settings(
            d.pop("activeFullSettings", UNSET)
        )

        def _parse_retry_settings(
            data: object,
        ) -> MacScheduleRetrySettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                retry_settings_type_0 = MacScheduleRetrySettings.from_dict(data)

                return retry_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MacScheduleRetrySettings | None | Unset, data)

        retry_settings = _parse_retry_settings(d.pop("retrySettings", UNSET))

        def _parse_backup_health_check_schedule_settings(
            data: object,
        ) -> MacBackupHealthCheckScheduleSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backup_health_check_schedule_settings_type_0 = (
                    MacBackupHealthCheckScheduleSettings.from_dict(data)
                )

                return backup_health_check_schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MacBackupHealthCheckScheduleSettings | None | Unset, data)

        backup_health_check_schedule_settings = (
            _parse_backup_health_check_schedule_settings(
                d.pop("backupHealthCheckScheduleSettings", UNSET)
            )
        )

        def _parse_synthetic_full_settings(
            data: object,
        ) -> MacSyntheticFullSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                synthetic_full_settings_type_0 = MacSyntheticFullSettings.from_dict(
                    data
                )

                return synthetic_full_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MacSyntheticFullSettings | None | Unset, data)

        synthetic_full_settings = _parse_synthetic_full_settings(
            d.pop("syntheticFullSettings", UNSET)
        )

        mac_job_schedule_settings = cls(
            schedule_type=schedule_type,
            daily_schedule_settings=daily_schedule_settings,
            monthly_schedule_settings=monthly_schedule_settings,
            periodically_schedule_settings=periodically_schedule_settings,
            active_full_settings=active_full_settings,
            retry_settings=retry_settings,
            backup_health_check_schedule_settings=backup_health_check_schedule_settings,
            synthetic_full_settings=synthetic_full_settings,
        )

        mac_job_schedule_settings.additional_properties = d
        return mac_job_schedule_settings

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
