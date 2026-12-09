from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.reseller_permissions_item import ResellerPermissionsItem
from ..models.reseller_status import ResellerStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.embedded_for_organization_children import (
        EmbeddedForOrganizationChildren,
    )
    from ..models.reseller_quota import ResellerQuota


T = TypeVar("T", bound="Reseller")


@_attrs_define
class Reseller:
    """
    Attributes:
        quota (ResellerQuota):
        instance_uid (UUID | Unset): UID assigned to a reseller.
        pro_partner_id (str | Unset): ProPartner Portal ID assigned to a reseller.
        name (str | Unset): Name of a reseller.
            > Can be changed using the `PatchOrganization` operation.
        status (ResellerStatus | Unset): Reseller status. Default: ResellerStatus.ACTIVE.
        permissions (list[ResellerPermissionsItem] | Unset): Array of the Veeam Service Provider Console components that
            a reseller can access.
        field_embedded (EmbeddedForOrganizationChildren | Unset): Resource representation of the related organization
            entity.
    """

    quota: ResellerQuota
    instance_uid: UUID | Unset = UNSET
    pro_partner_id: str | Unset = UNSET
    name: str | Unset = UNSET
    status: ResellerStatus | Unset = ResellerStatus.ACTIVE
    permissions: list[ResellerPermissionsItem] | Unset = UNSET
    field_embedded: EmbeddedForOrganizationChildren | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quota = self.quota.to_dict()

        instance_uid: str | Unset = UNSET
        if not isinstance(self.instance_uid, Unset):
            instance_uid = str(self.instance_uid)

        pro_partner_id = self.pro_partner_id

        name = self.name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        permissions: list[str] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = []
            for permissions_item_data in self.permissions:
                permissions_item = permissions_item_data.value
                permissions.append(permissions_item)

        field_embedded: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_embedded, Unset):
            field_embedded = self.field_embedded.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "quota": quota,
            }
        )
        if instance_uid is not UNSET:
            field_dict["instanceUid"] = instance_uid
        if pro_partner_id is not UNSET:
            field_dict["proPartnerId"] = pro_partner_id
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if field_embedded is not UNSET:
            field_dict["_embedded"] = field_embedded

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.embedded_for_organization_children import (
            EmbeddedForOrganizationChildren,
        )
        from ..models.reseller_quota import ResellerQuota

        d = dict(src_dict)
        quota = ResellerQuota.from_dict(d.pop("quota"))

        _instance_uid = d.pop("instanceUid", UNSET)
        instance_uid: UUID | Unset
        if isinstance(_instance_uid, Unset):
            instance_uid = UNSET
        else:
            instance_uid = UUID(_instance_uid)

        pro_partner_id = d.pop("proPartnerId", UNSET)

        name = d.pop("name", UNSET)

        _status = d.pop("status", UNSET)
        status: ResellerStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ResellerStatus(_status)

        _permissions = d.pop("permissions", UNSET)
        permissions: list[ResellerPermissionsItem] | Unset = UNSET
        if _permissions is not UNSET:
            permissions = []
            for permissions_item_data in _permissions:
                permissions_item = ResellerPermissionsItem(permissions_item_data)

                permissions.append(permissions_item)

        _field_embedded = d.pop("_embedded", UNSET)
        field_embedded: EmbeddedForOrganizationChildren | Unset
        if isinstance(_field_embedded, Unset):
            field_embedded = UNSET
        else:
            field_embedded = EmbeddedForOrganizationChildren.from_dict(_field_embedded)

        reseller = cls(
            quota=quota,
            instance_uid=instance_uid,
            pro_partner_id=pro_partner_id,
            name=name,
            status=status,
            permissions=permissions,
            field_embedded=field_embedded,
        )

        reseller.additional_properties = d
        return reseller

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
