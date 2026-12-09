from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.discovery_rule import DiscoveryRule
    from ..models.windows_discovery_rule import WindowsDiscoveryRule


T = TypeVar("T", bound="EmbeddedForWindowsDiscoveryRuleChildrenType0")


@_attrs_define
class EmbeddedForWindowsDiscoveryRuleChildrenType0:
    """Resource representation of the related Windows discovery rule entity.

    Attributes:
        discovery_rule (DiscoveryRule | None | Unset): Resource representation of a descovery rule.
        windows_discovery_rule (None | Unset | WindowsDiscoveryRule): Resource representation of a Windows discovery
            rule.
    """

    discovery_rule: DiscoveryRule | None | Unset = UNSET
    windows_discovery_rule: None | Unset | WindowsDiscoveryRule = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.discovery_rule import DiscoveryRule
        from ..models.windows_discovery_rule import WindowsDiscoveryRule

        discovery_rule: dict[str, Any] | None | Unset
        if isinstance(self.discovery_rule, Unset):
            discovery_rule = UNSET
        elif isinstance(self.discovery_rule, DiscoveryRule):
            discovery_rule = self.discovery_rule.to_dict()
        else:
            discovery_rule = self.discovery_rule

        windows_discovery_rule: dict[str, Any] | None | Unset
        if isinstance(self.windows_discovery_rule, Unset):
            windows_discovery_rule = UNSET
        elif isinstance(self.windows_discovery_rule, WindowsDiscoveryRule):
            windows_discovery_rule = self.windows_discovery_rule.to_dict()
        else:
            windows_discovery_rule = self.windows_discovery_rule

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if discovery_rule is not UNSET:
            field_dict["discoveryRule"] = discovery_rule
        if windows_discovery_rule is not UNSET:
            field_dict["windowsDiscoveryRule"] = windows_discovery_rule

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.discovery_rule import DiscoveryRule
        from ..models.windows_discovery_rule import WindowsDiscoveryRule

        d = dict(src_dict)

        def _parse_discovery_rule(data: object) -> DiscoveryRule | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                discovery_rule_type_0 = DiscoveryRule.from_dict(data)

                return discovery_rule_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DiscoveryRule | None | Unset, data)

        discovery_rule = _parse_discovery_rule(d.pop("discoveryRule", UNSET))

        def _parse_windows_discovery_rule(
            data: object,
        ) -> None | Unset | WindowsDiscoveryRule:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                windows_discovery_rule_type_0 = WindowsDiscoveryRule.from_dict(data)

                return windows_discovery_rule_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsDiscoveryRule, data)

        windows_discovery_rule = _parse_windows_discovery_rule(
            d.pop("windowsDiscoveryRule", UNSET)
        )

        embedded_for_windows_discovery_rule_children_type_0 = cls(
            discovery_rule=discovery_rule,
            windows_discovery_rule=windows_discovery_rule,
        )

        embedded_for_windows_discovery_rule_children_type_0.additional_properties = d
        return embedded_for_windows_discovery_rule_children_type_0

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
