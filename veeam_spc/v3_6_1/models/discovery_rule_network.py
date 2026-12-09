from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.machines_network_trust_options import MachinesNetworkTrustOptions


T = TypeVar("T", bound="DiscoveryRuleNetwork")


@_attrs_define
class DiscoveryRuleNetwork:
    """
    Example:
        {'networkName': 'Production', 'firstIp': '172.17.53.1', 'lastIp': '172.17.53.50'}

    Attributes:
        network_name (str): Name of a network configured in Veeam Service Provider Console.
        first_ip (str): First IP-address in the range set for discovery.
        last_ip (str): Last IP-address in the range set for discovery.
        trust_options (MachinesNetworkTrustOptions | None | Unset): Trust options for Linux computers in the selected
            range of IP addresses.
    """

    network_name: str
    first_ip: str
    last_ip: str
    trust_options: MachinesNetworkTrustOptions | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.machines_network_trust_options import MachinesNetworkTrustOptions

        network_name = self.network_name

        first_ip = self.first_ip

        last_ip = self.last_ip

        trust_options: dict[str, Any] | None | Unset
        if isinstance(self.trust_options, Unset):
            trust_options = UNSET
        elif isinstance(self.trust_options, MachinesNetworkTrustOptions):
            trust_options = self.trust_options.to_dict()
        else:
            trust_options = self.trust_options

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "networkName": network_name,
                "firstIp": first_ip,
                "lastIp": last_ip,
            }
        )
        if trust_options is not UNSET:
            field_dict["trustOptions"] = trust_options

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.machines_network_trust_options import MachinesNetworkTrustOptions

        d = dict(src_dict)
        network_name = d.pop("networkName")

        first_ip = d.pop("firstIp")

        last_ip = d.pop("lastIp")

        def _parse_trust_options(
            data: object,
        ) -> MachinesNetworkTrustOptions | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                trust_options_type_0 = MachinesNetworkTrustOptions.from_dict(data)

                return trust_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MachinesNetworkTrustOptions | None | Unset, data)

        trust_options = _parse_trust_options(d.pop("trustOptions", UNSET))

        discovery_rule_network = cls(
            network_name=network_name,
            first_ip=first_ip,
            last_ip=last_ip,
            trust_options=trust_options,
        )

        discovery_rule_network.additional_properties = d
        return discovery_rule_network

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
