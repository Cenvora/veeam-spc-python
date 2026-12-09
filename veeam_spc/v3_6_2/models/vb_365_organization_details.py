from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vb_365_hybrid_organization import Vb365HybridOrganization
    from ..models.vb_365_microsoft_365_organization import Vb365Microsoft365Organization
    from ..models.vb_365_on_premises_microsoft_organization import (
        Vb365OnPremisesMicrosoftOrganization,
    )


T = TypeVar("T", bound="Vb365OrganizationDetails")


@_attrs_define
class Vb365OrganizationDetails:
    """
    Attributes:
        microsoft_365_organization_details (None | Unset | Vb365Microsoft365Organization): Detailed information about a
            Microsoft 365 organization.
        on_premises_organization_details (None | Unset | Vb365OnPremisesMicrosoftOrganization): Detailed information
            about an on-premises Microsoft organization.
        hybrid_organization_details (None | Unset | Vb365HybridOrganization): Detailed information about a hybrid
            Microsoft organization.
    """

    microsoft_365_organization_details: None | Unset | Vb365Microsoft365Organization = (
        UNSET
    )
    on_premises_organization_details: (
        None | Unset | Vb365OnPremisesMicrosoftOrganization
    ) = UNSET
    hybrid_organization_details: None | Unset | Vb365HybridOrganization = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.vb_365_hybrid_organization import Vb365HybridOrganization
        from ..models.vb_365_microsoft_365_organization import (
            Vb365Microsoft365Organization,
        )
        from ..models.vb_365_on_premises_microsoft_organization import (
            Vb365OnPremisesMicrosoftOrganization,
        )

        microsoft_365_organization_details: dict[str, Any] | None | Unset
        if isinstance(self.microsoft_365_organization_details, Unset):
            microsoft_365_organization_details = UNSET
        elif isinstance(
            self.microsoft_365_organization_details, Vb365Microsoft365Organization
        ):
            microsoft_365_organization_details = (
                self.microsoft_365_organization_details.to_dict()
            )
        else:
            microsoft_365_organization_details = self.microsoft_365_organization_details

        on_premises_organization_details: dict[str, Any] | None | Unset
        if isinstance(self.on_premises_organization_details, Unset):
            on_premises_organization_details = UNSET
        elif isinstance(
            self.on_premises_organization_details, Vb365OnPremisesMicrosoftOrganization
        ):
            on_premises_organization_details = (
                self.on_premises_organization_details.to_dict()
            )
        else:
            on_premises_organization_details = self.on_premises_organization_details

        hybrid_organization_details: dict[str, Any] | None | Unset
        if isinstance(self.hybrid_organization_details, Unset):
            hybrid_organization_details = UNSET
        elif isinstance(self.hybrid_organization_details, Vb365HybridOrganization):
            hybrid_organization_details = self.hybrid_organization_details.to_dict()
        else:
            hybrid_organization_details = self.hybrid_organization_details

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if microsoft_365_organization_details is not UNSET:
            field_dict["microsoft365OrganizationDetails"] = (
                microsoft_365_organization_details
            )
        if on_premises_organization_details is not UNSET:
            field_dict["onPremisesOrganizationDetails"] = (
                on_premises_organization_details
            )
        if hybrid_organization_details is not UNSET:
            field_dict["hybridOrganizationDetails"] = hybrid_organization_details

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.vb_365_hybrid_organization import Vb365HybridOrganization
        from ..models.vb_365_microsoft_365_organization import (
            Vb365Microsoft365Organization,
        )
        from ..models.vb_365_on_premises_microsoft_organization import (
            Vb365OnPremisesMicrosoftOrganization,
        )

        d = dict(src_dict)

        def _parse_microsoft_365_organization_details(
            data: object,
        ) -> None | Unset | Vb365Microsoft365Organization:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                microsoft_365_organization_details_type_0 = (
                    Vb365Microsoft365Organization.from_dict(data)
                )

                return microsoft_365_organization_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Vb365Microsoft365Organization, data)

        microsoft_365_organization_details = _parse_microsoft_365_organization_details(
            d.pop("microsoft365OrganizationDetails", UNSET)
        )

        def _parse_on_premises_organization_details(
            data: object,
        ) -> None | Unset | Vb365OnPremisesMicrosoftOrganization:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                on_premises_organization_details_type_0 = (
                    Vb365OnPremisesMicrosoftOrganization.from_dict(data)
                )

                return on_premises_organization_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Vb365OnPremisesMicrosoftOrganization, data)

        on_premises_organization_details = _parse_on_premises_organization_details(
            d.pop("onPremisesOrganizationDetails", UNSET)
        )

        def _parse_hybrid_organization_details(
            data: object,
        ) -> None | Unset | Vb365HybridOrganization:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                hybrid_organization_details_type_0 = Vb365HybridOrganization.from_dict(
                    data
                )

                return hybrid_organization_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Vb365HybridOrganization, data)

        hybrid_organization_details = _parse_hybrid_organization_details(
            d.pop("hybridOrganizationDetails", UNSET)
        )

        vb_365_organization_details = cls(
            microsoft_365_organization_details=microsoft_365_organization_details,
            on_premises_organization_details=on_premises_organization_details,
            hybrid_organization_details=hybrid_organization_details,
        )

        vb_365_organization_details.additional_properties = d
        return vb_365_organization_details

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
