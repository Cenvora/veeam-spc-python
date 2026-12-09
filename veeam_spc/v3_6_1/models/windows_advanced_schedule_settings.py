from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.monthly_or_weekly_schedule_with_day_settings import (
        MonthlyOrWeeklyScheduleWithDaySettings,
    )


T = TypeVar("T", bound="WindowsAdvancedScheduleSettings")


@_attrs_define
class WindowsAdvancedScheduleSettings:
    """
    Attributes:
        synthetic_full_settings (MonthlyOrWeeklyScheduleWithDaySettings | None | Unset): Scheduling settings for
            periodically created synthetic full backups.
            > The `null` value indicates that periodic creation of synthetic full backups is disabled.
        active_full_settings (MonthlyOrWeeklyScheduleWithDaySettings | None | Unset): Scheduling settings for
            periodically created active full backups.
            > The `null` value indicates that periodic creation of active full backups is disabled.
    """

    synthetic_full_settings: MonthlyOrWeeklyScheduleWithDaySettings | None | Unset = (
        UNSET
    )
    active_full_settings: MonthlyOrWeeklyScheduleWithDaySettings | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.monthly_or_weekly_schedule_with_day_settings import (
            MonthlyOrWeeklyScheduleWithDaySettings,
        )

        synthetic_full_settings: dict[str, Any] | None | Unset
        if isinstance(self.synthetic_full_settings, Unset):
            synthetic_full_settings = UNSET
        elif isinstance(
            self.synthetic_full_settings, MonthlyOrWeeklyScheduleWithDaySettings
        ):
            synthetic_full_settings = self.synthetic_full_settings.to_dict()
        else:
            synthetic_full_settings = self.synthetic_full_settings

        active_full_settings: dict[str, Any] | None | Unset
        if isinstance(self.active_full_settings, Unset):
            active_full_settings = UNSET
        elif isinstance(
            self.active_full_settings, MonthlyOrWeeklyScheduleWithDaySettings
        ):
            active_full_settings = self.active_full_settings.to_dict()
        else:
            active_full_settings = self.active_full_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if synthetic_full_settings is not UNSET:
            field_dict["syntheticFullSettings"] = synthetic_full_settings
        if active_full_settings is not UNSET:
            field_dict["activeFullSettings"] = active_full_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.monthly_or_weekly_schedule_with_day_settings import (
            MonthlyOrWeeklyScheduleWithDaySettings,
        )

        d = dict(src_dict)

        def _parse_synthetic_full_settings(
            data: object,
        ) -> MonthlyOrWeeklyScheduleWithDaySettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                synthetic_full_settings_type_0 = (
                    MonthlyOrWeeklyScheduleWithDaySettings.from_dict(data)
                )

                return synthetic_full_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MonthlyOrWeeklyScheduleWithDaySettings | None | Unset, data)

        synthetic_full_settings = _parse_synthetic_full_settings(
            d.pop("syntheticFullSettings", UNSET)
        )

        def _parse_active_full_settings(
            data: object,
        ) -> MonthlyOrWeeklyScheduleWithDaySettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                active_full_settings_type_0 = (
                    MonthlyOrWeeklyScheduleWithDaySettings.from_dict(data)
                )

                return active_full_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MonthlyOrWeeklyScheduleWithDaySettings | None | Unset, data)

        active_full_settings = _parse_active_full_settings(
            d.pop("activeFullSettings", UNSET)
        )

        windows_advanced_schedule_settings = cls(
            synthetic_full_settings=synthetic_full_settings,
            active_full_settings=active_full_settings,
        )

        windows_advanced_schedule_settings.additional_properties = d
        return windows_advanced_schedule_settings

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
