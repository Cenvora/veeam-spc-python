from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.discovery_rule_schedule_settings_schedule_type import (
    DiscoveryRuleScheduleSettingsScheduleType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.discovery_rule_daily_schedule_settings import (
        DiscoveryRuleDailyScheduleSettings,
    )
    from ..models.discovery_rule_monthly_schedule_settings import (
        DiscoveryRuleMonthlyScheduleSettings,
    )
    from ..models.discovery_rule_periodical_schedule_settings import (
        DiscoveryRulePeriodicalScheduleSettings,
    )
    from ..models.time_zone import TimeZone


T = TypeVar("T", bound="DiscoveryRuleScheduleSettings")


@_attrs_define
class DiscoveryRuleScheduleSettings:
    """
    Attributes:
        schedule_type (DiscoveryRuleScheduleSettingsScheduleType): Schedule type Default:
            DiscoveryRuleScheduleSettingsScheduleType.NOTSCHEDULED.
        time_zone (None | TimeZone | Unset): Time zone settings.
        daily_schedule_settings (DiscoveryRuleDailyScheduleSettings | None | Unset): Scheduling settings required to run
            discovery daily.
        monthly_schedule_settings (DiscoveryRuleMonthlyScheduleSettings | None | Unset): Scheduling settings required to
            run discovery monthly.
        periodical_schedule_settings (DiscoveryRulePeriodicalScheduleSettings | None | Unset): Scheduling settings
            required to run discovery repeatedly throughout a day.
    """

    schedule_type: DiscoveryRuleScheduleSettingsScheduleType = (
        DiscoveryRuleScheduleSettingsScheduleType.NOTSCHEDULED
    )
    time_zone: None | TimeZone | Unset = UNSET
    daily_schedule_settings: DiscoveryRuleDailyScheduleSettings | None | Unset = UNSET
    monthly_schedule_settings: DiscoveryRuleMonthlyScheduleSettings | None | Unset = (
        UNSET
    )
    periodical_schedule_settings: (
        DiscoveryRulePeriodicalScheduleSettings | None | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.discovery_rule_daily_schedule_settings import (
            DiscoveryRuleDailyScheduleSettings,
        )
        from ..models.discovery_rule_monthly_schedule_settings import (
            DiscoveryRuleMonthlyScheduleSettings,
        )
        from ..models.discovery_rule_periodical_schedule_settings import (
            DiscoveryRulePeriodicalScheduleSettings,
        )
        from ..models.time_zone import TimeZone

        schedule_type = self.schedule_type.value

        time_zone: dict[str, Any] | None | Unset
        if isinstance(self.time_zone, Unset):
            time_zone = UNSET
        elif isinstance(self.time_zone, TimeZone):
            time_zone = self.time_zone.to_dict()
        else:
            time_zone = self.time_zone

        daily_schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.daily_schedule_settings, Unset):
            daily_schedule_settings = UNSET
        elif isinstance(
            self.daily_schedule_settings, DiscoveryRuleDailyScheduleSettings
        ):
            daily_schedule_settings = self.daily_schedule_settings.to_dict()
        else:
            daily_schedule_settings = self.daily_schedule_settings

        monthly_schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.monthly_schedule_settings, Unset):
            monthly_schedule_settings = UNSET
        elif isinstance(
            self.monthly_schedule_settings, DiscoveryRuleMonthlyScheduleSettings
        ):
            monthly_schedule_settings = self.monthly_schedule_settings.to_dict()
        else:
            monthly_schedule_settings = self.monthly_schedule_settings

        periodical_schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.periodical_schedule_settings, Unset):
            periodical_schedule_settings = UNSET
        elif isinstance(
            self.periodical_schedule_settings, DiscoveryRulePeriodicalScheduleSettings
        ):
            periodical_schedule_settings = self.periodical_schedule_settings.to_dict()
        else:
            periodical_schedule_settings = self.periodical_schedule_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "scheduleType": schedule_type,
            }
        )
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if daily_schedule_settings is not UNSET:
            field_dict["dailyScheduleSettings"] = daily_schedule_settings
        if monthly_schedule_settings is not UNSET:
            field_dict["monthlyScheduleSettings"] = monthly_schedule_settings
        if periodical_schedule_settings is not UNSET:
            field_dict["periodicalScheduleSettings"] = periodical_schedule_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.discovery_rule_daily_schedule_settings import (
            DiscoveryRuleDailyScheduleSettings,
        )
        from ..models.discovery_rule_monthly_schedule_settings import (
            DiscoveryRuleMonthlyScheduleSettings,
        )
        from ..models.discovery_rule_periodical_schedule_settings import (
            DiscoveryRulePeriodicalScheduleSettings,
        )
        from ..models.time_zone import TimeZone

        d = dict(src_dict)
        schedule_type = DiscoveryRuleScheduleSettingsScheduleType(d.pop("scheduleType"))

        def _parse_time_zone(data: object) -> None | TimeZone | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                time_zone_type_0 = TimeZone.from_dict(data)

                return time_zone_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TimeZone | Unset, data)

        time_zone = _parse_time_zone(d.pop("timeZone", UNSET))

        def _parse_daily_schedule_settings(
            data: object,
        ) -> DiscoveryRuleDailyScheduleSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                daily_schedule_settings_type_0 = (
                    DiscoveryRuleDailyScheduleSettings.from_dict(data)
                )

                return daily_schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DiscoveryRuleDailyScheduleSettings | None | Unset, data)

        daily_schedule_settings = _parse_daily_schedule_settings(
            d.pop("dailyScheduleSettings", UNSET)
        )

        def _parse_monthly_schedule_settings(
            data: object,
        ) -> DiscoveryRuleMonthlyScheduleSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                monthly_schedule_settings_type_0 = (
                    DiscoveryRuleMonthlyScheduleSettings.from_dict(data)
                )

                return monthly_schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DiscoveryRuleMonthlyScheduleSettings | None | Unset, data)

        monthly_schedule_settings = _parse_monthly_schedule_settings(
            d.pop("monthlyScheduleSettings", UNSET)
        )

        def _parse_periodical_schedule_settings(
            data: object,
        ) -> DiscoveryRulePeriodicalScheduleSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                periodical_schedule_settings_type_0 = (
                    DiscoveryRulePeriodicalScheduleSettings.from_dict(data)
                )

                return periodical_schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DiscoveryRulePeriodicalScheduleSettings | None | Unset, data)

        periodical_schedule_settings = _parse_periodical_schedule_settings(
            d.pop("periodicalScheduleSettings", UNSET)
        )

        discovery_rule_schedule_settings = cls(
            schedule_type=schedule_type,
            time_zone=time_zone,
            daily_schedule_settings=daily_schedule_settings,
            monthly_schedule_settings=monthly_schedule_settings,
            periodical_schedule_settings=periodical_schedule_settings,
        )

        discovery_rule_schedule_settings.additional_properties = d
        return discovery_rule_schedule_settings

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
