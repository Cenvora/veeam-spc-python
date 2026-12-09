from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.windows_periodically_schedule_window_settings import (
        WindowsPeriodicallyScheduleWindowSettings,
    )


T = TypeVar("T", bound="WindowsPeriodicalScheduleSettings")


@_attrs_define
class WindowsPeriodicalScheduleSettings:
    """
    Attributes:
        interval_in_minutes (int): Time interval for a periodically running job, in minutes.
        backup_window_settings (None | Unset | WindowsPeriodicallyScheduleWindowSettings): Permitted time window for a
            periodically running job.
    """

    interval_in_minutes: int
    backup_window_settings: None | Unset | WindowsPeriodicallyScheduleWindowSettings = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.windows_periodically_schedule_window_settings import (
            WindowsPeriodicallyScheduleWindowSettings,
        )

        interval_in_minutes = self.interval_in_minutes

        backup_window_settings: dict[str, Any] | None | Unset
        if isinstance(self.backup_window_settings, Unset):
            backup_window_settings = UNSET
        elif isinstance(
            self.backup_window_settings, WindowsPeriodicallyScheduleWindowSettings
        ):
            backup_window_settings = self.backup_window_settings.to_dict()
        else:
            backup_window_settings = self.backup_window_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "intervalInMinutes": interval_in_minutes,
            }
        )
        if backup_window_settings is not UNSET:
            field_dict["backupWindowSettings"] = backup_window_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.windows_periodically_schedule_window_settings import (
            WindowsPeriodicallyScheduleWindowSettings,
        )

        d = dict(src_dict)
        interval_in_minutes = d.pop("intervalInMinutes")

        def _parse_backup_window_settings(
            data: object,
        ) -> None | Unset | WindowsPeriodicallyScheduleWindowSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backup_window_settings_type_0 = (
                    WindowsPeriodicallyScheduleWindowSettings.from_dict(data)
                )

                return backup_window_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsPeriodicallyScheduleWindowSettings, data)

        backup_window_settings = _parse_backup_window_settings(
            d.pop("backupWindowSettings", UNSET)
        )

        windows_periodical_schedule_settings = cls(
            interval_in_minutes=interval_in_minutes,
            backup_window_settings=backup_window_settings,
        )

        windows_periodical_schedule_settings.additional_properties = d
        return windows_periodical_schedule_settings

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
