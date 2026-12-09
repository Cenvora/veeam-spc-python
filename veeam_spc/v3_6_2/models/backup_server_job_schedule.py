from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_server_job_schedule_options_backup_window import (
        BackupServerJobScheduleOptionsBackupWindow,
    )
    from ..models.backup_server_job_schedule_options_chaining import (
        BackupServerJobScheduleOptionsChaining,
    )
    from ..models.backup_server_job_schedule_options_daily import (
        BackupServerJobScheduleOptionsDaily,
    )
    from ..models.backup_server_job_schedule_options_monthly import (
        BackupServerJobScheduleOptionsMonthly,
    )
    from ..models.backup_server_job_schedule_options_periodically import (
        BackupServerJobScheduleOptionsPeriodically,
    )


T = TypeVar("T", bound="BackupServerJobSchedule")


@_attrs_define
class BackupServerJobSchedule:
    """
    Attributes:
        start_date_time (datetime.datetime | None | Unset): Start date and time of the next scheduled job session.
        start_date_time_utc (datetime.datetime | None | Unset): Start date and time of the next scheduled job session in
            UTC.
        daily_schedule_options (BackupServerJobScheduleOptionsDaily | None | Unset): Daily schedule settings.
        monthly_schedule_options (BackupServerJobScheduleOptionsMonthly | None | Unset): Monthly schedule settings.
        periodically_schedule_options (BackupServerJobScheduleOptionsPeriodically | None | Unset): Periodical schedule
            settings.
        backup_window_options (BackupServerJobScheduleOptionsBackupWindow | None | Unset): Backup window settings.
        continuous_schedule_enabled (bool | Unset): Indicates whether continuous schedule is enabled.
        chaining_options (BackupServerJobScheduleOptionsChaining | None | Unset): Job chaining settings.
    """

    start_date_time: datetime.datetime | None | Unset = UNSET
    start_date_time_utc: datetime.datetime | None | Unset = UNSET
    daily_schedule_options: BackupServerJobScheduleOptionsDaily | None | Unset = UNSET
    monthly_schedule_options: BackupServerJobScheduleOptionsMonthly | None | Unset = (
        UNSET
    )
    periodically_schedule_options: (
        BackupServerJobScheduleOptionsPeriodically | None | Unset
    ) = UNSET
    backup_window_options: BackupServerJobScheduleOptionsBackupWindow | None | Unset = (
        UNSET
    )
    continuous_schedule_enabled: bool | Unset = UNSET
    chaining_options: BackupServerJobScheduleOptionsChaining | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.backup_server_job_schedule_options_backup_window import (
            BackupServerJobScheduleOptionsBackupWindow,
        )
        from ..models.backup_server_job_schedule_options_chaining import (
            BackupServerJobScheduleOptionsChaining,
        )
        from ..models.backup_server_job_schedule_options_daily import (
            BackupServerJobScheduleOptionsDaily,
        )
        from ..models.backup_server_job_schedule_options_monthly import (
            BackupServerJobScheduleOptionsMonthly,
        )
        from ..models.backup_server_job_schedule_options_periodically import (
            BackupServerJobScheduleOptionsPeriodically,
        )

        start_date_time: None | str | Unset
        if isinstance(self.start_date_time, Unset):
            start_date_time = UNSET
        elif isinstance(self.start_date_time, datetime.datetime):
            start_date_time = self.start_date_time.isoformat()
        else:
            start_date_time = self.start_date_time

        start_date_time_utc: None | str | Unset
        if isinstance(self.start_date_time_utc, Unset):
            start_date_time_utc = UNSET
        elif isinstance(self.start_date_time_utc, datetime.datetime):
            start_date_time_utc = self.start_date_time_utc.isoformat()
        else:
            start_date_time_utc = self.start_date_time_utc

        daily_schedule_options: dict[str, Any] | None | Unset
        if isinstance(self.daily_schedule_options, Unset):
            daily_schedule_options = UNSET
        elif isinstance(
            self.daily_schedule_options, BackupServerJobScheduleOptionsDaily
        ):
            daily_schedule_options = self.daily_schedule_options.to_dict()
        else:
            daily_schedule_options = self.daily_schedule_options

        monthly_schedule_options: dict[str, Any] | None | Unset
        if isinstance(self.monthly_schedule_options, Unset):
            monthly_schedule_options = UNSET
        elif isinstance(
            self.monthly_schedule_options, BackupServerJobScheduleOptionsMonthly
        ):
            monthly_schedule_options = self.monthly_schedule_options.to_dict()
        else:
            monthly_schedule_options = self.monthly_schedule_options

        periodically_schedule_options: dict[str, Any] | None | Unset
        if isinstance(self.periodically_schedule_options, Unset):
            periodically_schedule_options = UNSET
        elif isinstance(
            self.periodically_schedule_options,
            BackupServerJobScheduleOptionsPeriodically,
        ):
            periodically_schedule_options = self.periodically_schedule_options.to_dict()
        else:
            periodically_schedule_options = self.periodically_schedule_options

        backup_window_options: dict[str, Any] | None | Unset
        if isinstance(self.backup_window_options, Unset):
            backup_window_options = UNSET
        elif isinstance(
            self.backup_window_options, BackupServerJobScheduleOptionsBackupWindow
        ):
            backup_window_options = self.backup_window_options.to_dict()
        else:
            backup_window_options = self.backup_window_options

        continuous_schedule_enabled = self.continuous_schedule_enabled

        chaining_options: dict[str, Any] | None | Unset
        if isinstance(self.chaining_options, Unset):
            chaining_options = UNSET
        elif isinstance(self.chaining_options, BackupServerJobScheduleOptionsChaining):
            chaining_options = self.chaining_options.to_dict()
        else:
            chaining_options = self.chaining_options

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if start_date_time is not UNSET:
            field_dict["startDateTime"] = start_date_time
        if start_date_time_utc is not UNSET:
            field_dict["startDateTimeUtc"] = start_date_time_utc
        if daily_schedule_options is not UNSET:
            field_dict["dailyScheduleOptions"] = daily_schedule_options
        if monthly_schedule_options is not UNSET:
            field_dict["monthlyScheduleOptions"] = monthly_schedule_options
        if periodically_schedule_options is not UNSET:
            field_dict["periodicallyScheduleOptions"] = periodically_schedule_options
        if backup_window_options is not UNSET:
            field_dict["backupWindowOptions"] = backup_window_options
        if continuous_schedule_enabled is not UNSET:
            field_dict["continuousScheduleEnabled"] = continuous_schedule_enabled
        if chaining_options is not UNSET:
            field_dict["chainingOptions"] = chaining_options

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_server_job_schedule_options_backup_window import (
            BackupServerJobScheduleOptionsBackupWindow,
        )
        from ..models.backup_server_job_schedule_options_chaining import (
            BackupServerJobScheduleOptionsChaining,
        )
        from ..models.backup_server_job_schedule_options_daily import (
            BackupServerJobScheduleOptionsDaily,
        )
        from ..models.backup_server_job_schedule_options_monthly import (
            BackupServerJobScheduleOptionsMonthly,
        )
        from ..models.backup_server_job_schedule_options_periodically import (
            BackupServerJobScheduleOptionsPeriodically,
        )

        d = dict(src_dict)

        def _parse_start_date_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_time_type_0 = datetime.datetime.fromisoformat(data)

                return start_date_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_date_time = _parse_start_date_time(d.pop("startDateTime", UNSET))

        def _parse_start_date_time_utc(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_time_utc_type_0 = datetime.datetime.fromisoformat(data)

                return start_date_time_utc_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_date_time_utc = _parse_start_date_time_utc(
            d.pop("startDateTimeUtc", UNSET)
        )

        def _parse_daily_schedule_options(
            data: object,
        ) -> BackupServerJobScheduleOptionsDaily | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                daily_schedule_options_type_0 = (
                    BackupServerJobScheduleOptionsDaily.from_dict(data)
                )

                return daily_schedule_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupServerJobScheduleOptionsDaily | None | Unset, data)

        daily_schedule_options = _parse_daily_schedule_options(
            d.pop("dailyScheduleOptions", UNSET)
        )

        def _parse_monthly_schedule_options(
            data: object,
        ) -> BackupServerJobScheduleOptionsMonthly | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                monthly_schedule_options_type_0 = (
                    BackupServerJobScheduleOptionsMonthly.from_dict(data)
                )

                return monthly_schedule_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupServerJobScheduleOptionsMonthly | None | Unset, data)

        monthly_schedule_options = _parse_monthly_schedule_options(
            d.pop("monthlyScheduleOptions", UNSET)
        )

        def _parse_periodically_schedule_options(
            data: object,
        ) -> BackupServerJobScheduleOptionsPeriodically | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                periodically_schedule_options_type_0 = (
                    BackupServerJobScheduleOptionsPeriodically.from_dict(data)
                )

                return periodically_schedule_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupServerJobScheduleOptionsPeriodically | None | Unset, data)

        periodically_schedule_options = _parse_periodically_schedule_options(
            d.pop("periodicallyScheduleOptions", UNSET)
        )

        def _parse_backup_window_options(
            data: object,
        ) -> BackupServerJobScheduleOptionsBackupWindow | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backup_window_options_type_0 = (
                    BackupServerJobScheduleOptionsBackupWindow.from_dict(data)
                )

                return backup_window_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupServerJobScheduleOptionsBackupWindow | None | Unset, data)

        backup_window_options = _parse_backup_window_options(
            d.pop("backupWindowOptions", UNSET)
        )

        continuous_schedule_enabled = d.pop("continuousScheduleEnabled", UNSET)

        def _parse_chaining_options(
            data: object,
        ) -> BackupServerJobScheduleOptionsChaining | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                chaining_options_type_0 = (
                    BackupServerJobScheduleOptionsChaining.from_dict(data)
                )

                return chaining_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupServerJobScheduleOptionsChaining | None | Unset, data)

        chaining_options = _parse_chaining_options(d.pop("chainingOptions", UNSET))

        backup_server_job_schedule = cls(
            start_date_time=start_date_time,
            start_date_time_utc=start_date_time_utc,
            daily_schedule_options=daily_schedule_options,
            monthly_schedule_options=monthly_schedule_options,
            periodically_schedule_options=periodically_schedule_options,
            backup_window_options=backup_window_options,
            continuous_schedule_enabled=continuous_schedule_enabled,
            chaining_options=chaining_options,
        )

        backup_server_job_schedule.additional_properties = d
        return backup_server_job_schedule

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
