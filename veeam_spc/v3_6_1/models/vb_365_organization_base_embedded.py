from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vb_365_organization_details import Vb365OrganizationDetails
    from ..models.vb_365_server import Vb365Server


T = TypeVar("T", bound="Vb365OrganizationBaseEmbedded")


@_attrs_define
class Vb365OrganizationBaseEmbedded:
    """
    Attributes:
        organization_details (None | Unset | Vb365OrganizationDetails): Microsoft organization details.
        vb_365_server (None | Unset | Vb365Server): Information on a Veeam Backup for Microsoft 365 server.
    """

    organization_details: None | Unset | Vb365OrganizationDetails = UNSET
    vb_365_server: None | Unset | Vb365Server = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.vb_365_organization_details import Vb365OrganizationDetails
        from ..models.vb_365_server import Vb365Server

        organization_details: dict[str, Any] | None | Unset
        if isinstance(self.organization_details, Unset):
            organization_details = UNSET
        elif isinstance(self.organization_details, Vb365OrganizationDetails):
            organization_details = self.organization_details.to_dict()
        else:
            organization_details = self.organization_details

        vb_365_server: dict[str, Any] | None | Unset
        if isinstance(self.vb_365_server, Unset):
            vb_365_server = UNSET
        elif isinstance(self.vb_365_server, Vb365Server):
            vb_365_server = self.vb_365_server.to_dict()
        else:
            vb_365_server = self.vb_365_server

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if organization_details is not UNSET:
            field_dict["organizationDetails"] = organization_details
        if vb_365_server is not UNSET:
            field_dict["vb365Server"] = vb_365_server

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.vb_365_organization_details import Vb365OrganizationDetails
        from ..models.vb_365_server import Vb365Server

        d = dict(src_dict)

        def _parse_organization_details(
            data: object,
        ) -> None | Unset | Vb365OrganizationDetails:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                organization_details_type_0 = Vb365OrganizationDetails.from_dict(data)

                return organization_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Vb365OrganizationDetails, data)

        organization_details = _parse_organization_details(
            d.pop("organizationDetails", UNSET)
        )

        def _parse_vb_365_server(data: object) -> None | Unset | Vb365Server:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                vb_365_server_type_0 = Vb365Server.from_dict(data)

                return vb_365_server_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Vb365Server, data)

        vb_365_server = _parse_vb_365_server(d.pop("vb365Server", UNSET))

        vb_365_organization_base_embedded = cls(
            organization_details=organization_details,
            vb_365_server=vb_365_server,
        )

        vb_365_organization_base_embedded.additional_properties = d
        return vb_365_organization_base_embedded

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
