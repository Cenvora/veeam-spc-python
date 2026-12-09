from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.vdc_vault_country import VdcVaultCountry
    from ..models.vdc_vault_data_center import VdcVaultDataCenter
    from ..models.vdc_vault_subscription import VdcVaultSubscription
    from ..models.vdc_vault_tenant import VdcVaultTenant


T = TypeVar("T", bound="VdcStorageVaultEmbeddedType0")


@_attrs_define
class VdcStorageVaultEmbeddedType0:
    """
    Attributes:
        country (None | Unset | VdcVaultCountry): Country where a storage vault is located.
        data_center (None | Unset | VdcVaultDataCenter): Veeam Data Cloud Vault datacenter.
        tenant (None | Unset | VdcVaultTenant): Veeam Data Cloud Vault tenant.
        subscription (None | Unset | VdcVaultSubscription): Veeam Data Cloud Vault subscription.
    """

    country: None | Unset | VdcVaultCountry = UNSET
    data_center: None | Unset | VdcVaultDataCenter = UNSET
    tenant: None | Unset | VdcVaultTenant = UNSET
    subscription: None | Unset | VdcVaultSubscription = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.vdc_vault_country import VdcVaultCountry
        from ..models.vdc_vault_data_center import VdcVaultDataCenter
        from ..models.vdc_vault_subscription import VdcVaultSubscription
        from ..models.vdc_vault_tenant import VdcVaultTenant

        country: dict[str, Any] | None | Unset
        if isinstance(self.country, Unset):
            country = UNSET
        elif isinstance(self.country, VdcVaultCountry):
            country = self.country.to_dict()
        else:
            country = self.country

        data_center: dict[str, Any] | None | Unset
        if isinstance(self.data_center, Unset):
            data_center = UNSET
        elif isinstance(self.data_center, VdcVaultDataCenter):
            data_center = self.data_center.to_dict()
        else:
            data_center = self.data_center

        tenant: dict[str, Any] | None | Unset
        if isinstance(self.tenant, Unset):
            tenant = UNSET
        elif isinstance(self.tenant, VdcVaultTenant):
            tenant = self.tenant.to_dict()
        else:
            tenant = self.tenant

        subscription: dict[str, Any] | None | Unset
        if isinstance(self.subscription, Unset):
            subscription = UNSET
        elif isinstance(self.subscription, VdcVaultSubscription):
            subscription = self.subscription.to_dict()
        else:
            subscription = self.subscription

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if country is not UNSET:
            field_dict["country"] = country
        if data_center is not UNSET:
            field_dict["dataCenter"] = data_center
        if tenant is not UNSET:
            field_dict["tenant"] = tenant
        if subscription is not UNSET:
            field_dict["subscription"] = subscription

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.vdc_vault_country import VdcVaultCountry
        from ..models.vdc_vault_data_center import VdcVaultDataCenter
        from ..models.vdc_vault_subscription import VdcVaultSubscription
        from ..models.vdc_vault_tenant import VdcVaultTenant

        d = dict(src_dict)

        def _parse_country(data: object) -> None | Unset | VdcVaultCountry:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                country_type_0 = VdcVaultCountry.from_dict(data)

                return country_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VdcVaultCountry, data)

        country = _parse_country(d.pop("country", UNSET))

        def _parse_data_center(data: object) -> None | Unset | VdcVaultDataCenter:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_center_type_0 = VdcVaultDataCenter.from_dict(data)

                return data_center_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VdcVaultDataCenter, data)

        data_center = _parse_data_center(d.pop("dataCenter", UNSET))

        def _parse_tenant(data: object) -> None | Unset | VdcVaultTenant:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tenant_type_0 = VdcVaultTenant.from_dict(data)

                return tenant_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VdcVaultTenant, data)

        tenant = _parse_tenant(d.pop("tenant", UNSET))

        def _parse_subscription(data: object) -> None | Unset | VdcVaultSubscription:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                subscription_type_0 = VdcVaultSubscription.from_dict(data)

                return subscription_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VdcVaultSubscription, data)

        subscription = _parse_subscription(d.pop("subscription", UNSET))

        vdc_storage_vault_embedded_type_0 = cls(
            country=country,
            data_center=data_center,
            tenant=tenant,
            subscription=subscription,
        )

        vdc_storage_vault_embedded_type_0.additional_properties = d
        return vdc_storage_vault_embedded_type_0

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
