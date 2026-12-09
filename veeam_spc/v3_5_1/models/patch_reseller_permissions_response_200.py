from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.reseller_permissions_item import ResellerPermissionsItem
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.response_error import ResponseError
    from ..models.response_metadata import ResponseMetadata


T = TypeVar("T", bound="PatchResellerPermissionsResponse200")


@_attrs_define
class PatchResellerPermissionsResponse200:
    """
    Attributes:
        meta (ResponseMetadata | Unset):
        data (list[ResellerPermissionsItem] | Unset): Array of the Veeam Service Provider Console components that a
            reseller can access.
        errors (list[ResponseError] | Unset):
    """

    meta: ResponseMetadata | Unset = UNSET
    data: list[ResellerPermissionsItem] | Unset = UNSET
    errors: list[ResponseError] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        meta: dict[str, Any] | Unset = UNSET
        if not isinstance(self.meta, Unset):
            meta = self.meta.to_dict()

        data: list[str] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for componentsschemas_reseller_permissions_item_data in self.data:
                componentsschemas_reseller_permissions_item = (
                    componentsschemas_reseller_permissions_item_data.value
                )
                data.append(componentsschemas_reseller_permissions_item)

        errors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = []
            for errors_item_data in self.errors:
                errors_item = errors_item_data.to_dict()
                errors.append(errors_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if meta is not UNSET:
            field_dict["meta"] = meta
        if data is not UNSET:
            field_dict["data"] = data
        if errors is not UNSET:
            field_dict["errors"] = errors

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.response_error import ResponseError
        from ..models.response_metadata import ResponseMetadata

        d = dict(src_dict)
        _meta = d.pop("meta", UNSET)
        meta: ResponseMetadata | Unset
        if isinstance(_meta, Unset):
            meta = UNSET
        else:
            meta = ResponseMetadata.from_dict(_meta)

        _data = d.pop("data", UNSET)
        data: list[ResellerPermissionsItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for componentsschemas_reseller_permissions_item_data in _data:
                componentsschemas_reseller_permissions_item = ResellerPermissionsItem(
                    componentsschemas_reseller_permissions_item_data
                )

                data.append(componentsschemas_reseller_permissions_item)

        _errors = d.pop("errors", UNSET)
        errors: list[ResponseError] | Unset = UNSET
        if _errors is not UNSET:
            errors = []
            for errors_item_data in _errors:
                errors_item = ResponseError.from_dict(errors_item_data)

                errors.append(errors_item)

        patch_reseller_permissions_response_200 = cls(
            meta=meta,
            data=data,
            errors=errors,
        )

        patch_reseller_permissions_response_200.additional_properties = d
        return patch_reseller_permissions_response_200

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
