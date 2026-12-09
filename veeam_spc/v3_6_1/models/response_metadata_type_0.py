from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.paging_information import PagingInformation


T = TypeVar("T", bound="ResponseMetadataType0")


@_attrs_define
class ResponseMetadataType0:
    """
    Attributes:
        paging_info (None | PagingInformation | Unset): Paging information.
    """

    paging_info: None | PagingInformation | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.paging_information import PagingInformation

        paging_info: dict[str, Any] | None | Unset
        if isinstance(self.paging_info, Unset):
            paging_info = UNSET
        elif isinstance(self.paging_info, PagingInformation):
            paging_info = self.paging_info.to_dict()
        else:
            paging_info = self.paging_info

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if paging_info is not UNSET:
            field_dict["pagingInfo"] = paging_info

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.paging_information import PagingInformation

        d = dict(src_dict)

        def _parse_paging_info(data: object) -> None | PagingInformation | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                paging_info_type_0 = PagingInformation.from_dict(data)

                return paging_info_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PagingInformation | Unset, data)

        paging_info = _parse_paging_info(d.pop("pagingInfo", UNSET))

        response_metadata_type_0 = cls(
            paging_info=paging_info,
        )

        response_metadata_type_0.additional_properties = d
        return response_metadata_type_0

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
