from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vb_365_organization_base import Vb365OrganizationBase


T = TypeVar("T", bound="Vb365OrganizationChildrenEmbedded")


@_attrs_define
class Vb365OrganizationChildrenEmbedded:
    """
    Attributes:
        organization_base (None | Unset | Vb365OrganizationBase): Resource representation of a source Microsoft
            organization.
    """

    organization_base: None | Unset | Vb365OrganizationBase = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.vb_365_organization_base import Vb365OrganizationBase

        organization_base: dict[str, Any] | None | Unset
        if isinstance(self.organization_base, Unset):
            organization_base = UNSET
        elif isinstance(self.organization_base, Vb365OrganizationBase):
            organization_base = self.organization_base.to_dict()
        else:
            organization_base = self.organization_base

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if organization_base is not UNSET:
            field_dict["organizationBase"] = organization_base

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.vb_365_organization_base import Vb365OrganizationBase

        d = dict(src_dict)

        def _parse_organization_base(
            data: object,
        ) -> None | Unset | Vb365OrganizationBase:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                organization_base_type_0 = Vb365OrganizationBase.from_dict(data)

                return organization_base_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Vb365OrganizationBase, data)

        organization_base = _parse_organization_base(d.pop("organizationBase", UNSET))

        vb_365_organization_children_embedded = cls(
            organization_base=organization_base,
        )

        vb_365_organization_children_embedded.additional_properties = d
        return vb_365_organization_children_embedded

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
