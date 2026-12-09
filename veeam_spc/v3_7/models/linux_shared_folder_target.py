from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.linux_shared_folder_target_target_type import (
    LinuxSharedFolderTargetTargetType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.linux_common_credentials import LinuxCommonCredentials


T = TypeVar("T", bound="LinuxSharedFolderTarget")


@_attrs_define
class LinuxSharedFolderTarget:
    """
    Attributes:
        target_type (LinuxSharedFolderTargetTargetType): Type of a network shared folder. Default:
            LinuxSharedFolderTargetTargetType.NFS.
        path (str): Path to a network shared folder.'
        credentials (LinuxCommonCredentials | None | Unset): Credentials of a user account that has access permissions
            on a shared folder.
    """

    path: str
    target_type: LinuxSharedFolderTargetTargetType = (
        LinuxSharedFolderTargetTargetType.NFS
    )
    credentials: LinuxCommonCredentials | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.linux_common_credentials import LinuxCommonCredentials

        target_type = self.target_type.value

        path = self.path

        credentials: dict[str, Any] | None | Unset
        if isinstance(self.credentials, Unset):
            credentials = UNSET
        elif isinstance(self.credentials, LinuxCommonCredentials):
            credentials = self.credentials.to_dict()
        else:
            credentials = self.credentials

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "targetType": target_type,
                "path": path,
            }
        )
        if credentials is not UNSET:
            field_dict["credentials"] = credentials

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.linux_common_credentials import LinuxCommonCredentials

        d = dict(src_dict)
        target_type = LinuxSharedFolderTargetTargetType(d.pop("targetType"))

        path = d.pop("path")

        def _parse_credentials(data: object) -> LinuxCommonCredentials | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credentials_type_0 = LinuxCommonCredentials.from_dict(data)

                return credentials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxCommonCredentials | None | Unset, data)

        credentials = _parse_credentials(d.pop("credentials", UNSET))

        linux_shared_folder_target = cls(
            target_type=target_type,
            path=path,
            credentials=credentials,
        )

        linux_shared_folder_target.additional_properties = d
        return linux_shared_folder_target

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
