from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.company_hosted_services import CompanyHostedServices
    from ..models.company_remote_services import CompanyRemoteServices


T = TypeVar("T", bound="CompanyServices")


@_attrs_define
class CompanyServices:
    """
    Attributes:
        hosted_services (CompanyHostedServices | None | Unset): Hosted services provided to a company.
        remote_services (CompanyRemoteServices | None | Unset): Remote services that a company is allowed to manage.
    """

    hosted_services: CompanyHostedServices | None | Unset = UNSET
    remote_services: CompanyRemoteServices | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.company_hosted_services import CompanyHostedServices
        from ..models.company_remote_services import CompanyRemoteServices

        hosted_services: dict[str, Any] | None | Unset
        if isinstance(self.hosted_services, Unset):
            hosted_services = UNSET
        elif isinstance(self.hosted_services, CompanyHostedServices):
            hosted_services = self.hosted_services.to_dict()
        else:
            hosted_services = self.hosted_services

        remote_services: dict[str, Any] | None | Unset
        if isinstance(self.remote_services, Unset):
            remote_services = UNSET
        elif isinstance(self.remote_services, CompanyRemoteServices):
            remote_services = self.remote_services.to_dict()
        else:
            remote_services = self.remote_services

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hosted_services is not UNSET:
            field_dict["hostedServices"] = hosted_services
        if remote_services is not UNSET:
            field_dict["remoteServices"] = remote_services

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.company_hosted_services import CompanyHostedServices
        from ..models.company_remote_services import CompanyRemoteServices

        d = dict(src_dict)

        def _parse_hosted_services(
            data: object,
        ) -> CompanyHostedServices | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                hosted_services_type_0 = CompanyHostedServices.from_dict(data)

                return hosted_services_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CompanyHostedServices | None | Unset, data)

        hosted_services = _parse_hosted_services(d.pop("hostedServices", UNSET))

        def _parse_remote_services(
            data: object,
        ) -> CompanyRemoteServices | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                remote_services_type_0 = CompanyRemoteServices.from_dict(data)

                return remote_services_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CompanyRemoteServices | None | Unset, data)

        remote_services = _parse_remote_services(d.pop("remoteServices", UNSET))

        company_services = cls(
            hosted_services=hosted_services,
            remote_services=remote_services,
        )

        company_services.additional_properties = d
        return company_services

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
