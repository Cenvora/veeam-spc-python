from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mac_common_credentials import MacCommonCredentials


T = TypeVar("T", bound="MacSharedFolderTarget")


@_attrs_define
class MacSharedFolderTarget:
    """
    Attributes:
        path (str): Path to a network shared folder.
        credentials (MacCommonCredentials | None | Unset): Credentials of a user account that has access permissions on
            a shared folder.
    """

    path: str
    credentials: MacCommonCredentials | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.mac_common_credentials import MacCommonCredentials

        path = self.path

        credentials: dict[str, Any] | None | Unset
        if isinstance(self.credentials, Unset):
            credentials = UNSET
        elif isinstance(self.credentials, MacCommonCredentials):
            credentials = self.credentials.to_dict()
        else:
            credentials = self.credentials

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "path": path,
            }
        )
        if credentials is not UNSET:
            field_dict["credentials"] = credentials

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.mac_common_credentials import MacCommonCredentials

        d = dict(src_dict)
        path = d.pop("path")

        def _parse_credentials(data: object) -> MacCommonCredentials | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credentials_type_0 = MacCommonCredentials.from_dict(data)

                return credentials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MacCommonCredentials | None | Unset, data)

        credentials = _parse_credentials(d.pop("credentials", UNSET))

        mac_shared_folder_target = cls(
            path=path,
            credentials=credentials,
        )

        mac_shared_folder_target.additional_properties = d
        return mac_shared_folder_target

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
