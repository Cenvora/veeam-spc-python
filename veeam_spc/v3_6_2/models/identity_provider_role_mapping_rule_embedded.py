from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.identity_provider import IdentityProvider


T = TypeVar("T", bound="IdentityProviderRoleMappingRuleEmbedded")


@_attrs_define
class IdentityProviderRoleMappingRuleEmbedded:
    """Resource representation of the related identity provider entity.

    Attributes:
        provider_info (IdentityProvider | None | Unset): Resource representation of an identity provider.
    """

    provider_info: IdentityProvider | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.identity_provider import IdentityProvider

        provider_info: dict[str, Any] | None | Unset
        if isinstance(self.provider_info, Unset):
            provider_info = UNSET
        elif isinstance(self.provider_info, IdentityProvider):
            provider_info = self.provider_info.to_dict()
        else:
            provider_info = self.provider_info

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if provider_info is not UNSET:
            field_dict["providerInfo"] = provider_info

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.identity_provider import IdentityProvider

        d = dict(src_dict)

        def _parse_provider_info(data: object) -> IdentityProvider | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                provider_info_type_0 = IdentityProvider.from_dict(data)

                return provider_info_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(IdentityProvider | None | Unset, data)

        provider_info = _parse_provider_info(d.pop("providerInfo", UNSET))

        identity_provider_role_mapping_rule_embedded = cls(
            provider_info=provider_info,
        )

        identity_provider_role_mapping_rule_embedded.additional_properties = d
        return identity_provider_role_mapping_rule_embedded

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
