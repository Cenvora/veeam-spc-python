from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.windows_gfs_monthly_retention_settings import (
        WindowsGfsMonthlyRetentionSettings,
    )
    from ..models.windows_gfs_weekly_retention_settings import (
        WindowsGfsWeeklyRetentionSettings,
    )
    from ..models.windows_gfs_yearly_retention_settings import (
        WindowsGfsYearlyRetentionSettings,
    )


T = TypeVar("T", bound="WindowsGfsRetentionSettings")


@_attrs_define
class WindowsGfsRetentionSettings:
    """
    Attributes:
        weekly (None | Unset | WindowsGfsWeeklyRetentionSettings): GFS retention policy settings for weekly full
            backups.
            The `null` value indicates that long-term retention is disabled for weekly full backups.
        monthly (None | Unset | WindowsGfsMonthlyRetentionSettings): GFS retention policy settings for monthly full
            backups.
            > The `null` value indicates that long-term retention is disabled for monthly full backups.
        yearly (None | Unset | WindowsGfsYearlyRetentionSettings): GFS retention policy settings for yearly full
            backups.
            > The `null` value indicates that long-term retention is disabled for yearly full backups.
    """

    weekly: None | Unset | WindowsGfsWeeklyRetentionSettings = UNSET
    monthly: None | Unset | WindowsGfsMonthlyRetentionSettings = UNSET
    yearly: None | Unset | WindowsGfsYearlyRetentionSettings = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.windows_gfs_monthly_retention_settings import (
            WindowsGfsMonthlyRetentionSettings,
        )
        from ..models.windows_gfs_weekly_retention_settings import (
            WindowsGfsWeeklyRetentionSettings,
        )
        from ..models.windows_gfs_yearly_retention_settings import (
            WindowsGfsYearlyRetentionSettings,
        )

        weekly: dict[str, Any] | None | Unset
        if isinstance(self.weekly, Unset):
            weekly = UNSET
        elif isinstance(self.weekly, WindowsGfsWeeklyRetentionSettings):
            weekly = self.weekly.to_dict()
        else:
            weekly = self.weekly

        monthly: dict[str, Any] | None | Unset
        if isinstance(self.monthly, Unset):
            monthly = UNSET
        elif isinstance(self.monthly, WindowsGfsMonthlyRetentionSettings):
            monthly = self.monthly.to_dict()
        else:
            monthly = self.monthly

        yearly: dict[str, Any] | None | Unset
        if isinstance(self.yearly, Unset):
            yearly = UNSET
        elif isinstance(self.yearly, WindowsGfsYearlyRetentionSettings):
            yearly = self.yearly.to_dict()
        else:
            yearly = self.yearly

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if weekly is not UNSET:
            field_dict["weekly"] = weekly
        if monthly is not UNSET:
            field_dict["monthly"] = monthly
        if yearly is not UNSET:
            field_dict["yearly"] = yearly

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.windows_gfs_monthly_retention_settings import (
            WindowsGfsMonthlyRetentionSettings,
        )
        from ..models.windows_gfs_weekly_retention_settings import (
            WindowsGfsWeeklyRetentionSettings,
        )
        from ..models.windows_gfs_yearly_retention_settings import (
            WindowsGfsYearlyRetentionSettings,
        )

        d = dict(src_dict)

        def _parse_weekly(
            data: object,
        ) -> None | Unset | WindowsGfsWeeklyRetentionSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                weekly_type_0 = WindowsGfsWeeklyRetentionSettings.from_dict(data)

                return weekly_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsGfsWeeklyRetentionSettings, data)

        weekly = _parse_weekly(d.pop("weekly", UNSET))

        def _parse_monthly(
            data: object,
        ) -> None | Unset | WindowsGfsMonthlyRetentionSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                monthly_type_0 = WindowsGfsMonthlyRetentionSettings.from_dict(data)

                return monthly_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsGfsMonthlyRetentionSettings, data)

        monthly = _parse_monthly(d.pop("monthly", UNSET))

        def _parse_yearly(
            data: object,
        ) -> None | Unset | WindowsGfsYearlyRetentionSettings:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                yearly_type_0 = WindowsGfsYearlyRetentionSettings.from_dict(data)

                return yearly_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsGfsYearlyRetentionSettings, data)

        yearly = _parse_yearly(d.pop("yearly", UNSET))

        windows_gfs_retention_settings = cls(
            weekly=weekly,
            monthly=monthly,
            yearly=yearly,
        )

        windows_gfs_retention_settings.additional_properties = d
        return windows_gfs_retention_settings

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
