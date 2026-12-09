from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.windows_backup_target_target_type import WindowsBackupTargetTargetType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.windows_backup_repository_target import WindowsBackupRepositoryTarget
    from ..models.windows_cloud_repository_target import WindowsCloudRepositoryTarget
    from ..models.windows_shared_folder_target import WindowsSharedFolderTarget


T = TypeVar("T", bound="WindowsBackupTarget")


@_attrs_define
class WindowsBackupTarget:
    """
    Attributes:
        target_type (WindowsBackupTargetTargetType): Target location for the created backup.
            > To store entire computer backups on the `LocalFolder` target location, you must use an external drive.
            > The `OneDrive` and `ObjectStorage` target locations cannot be assigned using REST API.
        local_path (None | str | Unset): Path to the folder where backup files must be stored.
            > Required for the `LocalFolder` target location.
        shared_folder (None | Unset | WindowsSharedFolderTarget): Shared folder settings.
            > Required for the `SharedFolder` target location.
        backup_repository (None | Unset | WindowsBackupRepositoryTarget): Veeam Backup & Replication repository
            settings.
            > Required for the `BackupRepository` target location.
        cloud_repository (None | Unset | WindowsCloudRepositoryTarget): Cloud repository settings.
            > Optional for the `CloudRepository` target location.
    """

    target_type: WindowsBackupTargetTargetType
    local_path: None | str | Unset = UNSET
    shared_folder: None | Unset | WindowsSharedFolderTarget = UNSET
    backup_repository: None | Unset | WindowsBackupRepositoryTarget = UNSET
    cloud_repository: None | Unset | WindowsCloudRepositoryTarget = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.windows_backup_repository_target import (
            WindowsBackupRepositoryTarget,
        )
        from ..models.windows_cloud_repository_target import (
            WindowsCloudRepositoryTarget,
        )
        from ..models.windows_shared_folder_target import WindowsSharedFolderTarget

        target_type = self.target_type.value

        local_path: None | str | Unset
        if isinstance(self.local_path, Unset):
            local_path = UNSET
        else:
            local_path = self.local_path

        shared_folder: dict[str, Any] | None | Unset
        if isinstance(self.shared_folder, Unset):
            shared_folder = UNSET
        elif isinstance(self.shared_folder, WindowsSharedFolderTarget):
            shared_folder = self.shared_folder.to_dict()
        else:
            shared_folder = self.shared_folder

        backup_repository: dict[str, Any] | None | Unset
        if isinstance(self.backup_repository, Unset):
            backup_repository = UNSET
        elif isinstance(self.backup_repository, WindowsBackupRepositoryTarget):
            backup_repository = self.backup_repository.to_dict()
        else:
            backup_repository = self.backup_repository

        cloud_repository: dict[str, Any] | None | Unset
        if isinstance(self.cloud_repository, Unset):
            cloud_repository = UNSET
        elif isinstance(self.cloud_repository, WindowsCloudRepositoryTarget):
            cloud_repository = self.cloud_repository.to_dict()
        else:
            cloud_repository = self.cloud_repository

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "targetType": target_type,
            }
        )
        if local_path is not UNSET:
            field_dict["localPath"] = local_path
        if shared_folder is not UNSET:
            field_dict["sharedFolder"] = shared_folder
        if backup_repository is not UNSET:
            field_dict["backupRepository"] = backup_repository
        if cloud_repository is not UNSET:
            field_dict["cloudRepository"] = cloud_repository

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.windows_backup_repository_target import (
            WindowsBackupRepositoryTarget,
        )
        from ..models.windows_cloud_repository_target import (
            WindowsCloudRepositoryTarget,
        )
        from ..models.windows_shared_folder_target import WindowsSharedFolderTarget

        d = dict(src_dict)
        target_type = WindowsBackupTargetTargetType(d.pop("targetType"))

        def _parse_local_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        local_path = _parse_local_path(d.pop("localPath", UNSET))

        def _parse_shared_folder(
            data: object,
        ) -> None | Unset | WindowsSharedFolderTarget:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                shared_folder_type_0 = WindowsSharedFolderTarget.from_dict(data)

                return shared_folder_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsSharedFolderTarget, data)

        shared_folder = _parse_shared_folder(d.pop("sharedFolder", UNSET))

        def _parse_backup_repository(
            data: object,
        ) -> None | Unset | WindowsBackupRepositoryTarget:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backup_repository_type_0 = WindowsBackupRepositoryTarget.from_dict(data)

                return backup_repository_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsBackupRepositoryTarget, data)

        backup_repository = _parse_backup_repository(d.pop("backupRepository", UNSET))

        def _parse_cloud_repository(
            data: object,
        ) -> None | Unset | WindowsCloudRepositoryTarget:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cloud_repository_type_0 = WindowsCloudRepositoryTarget.from_dict(data)

                return cloud_repository_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsCloudRepositoryTarget, data)

        cloud_repository = _parse_cloud_repository(d.pop("cloudRepository", UNSET))

        windows_backup_target = cls(
            target_type=target_type,
            local_path=local_path,
            shared_folder=shared_folder,
            backup_repository=backup_repository,
            cloud_repository=cloud_repository,
        )

        windows_backup_target.additional_properties = d
        return windows_backup_target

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
