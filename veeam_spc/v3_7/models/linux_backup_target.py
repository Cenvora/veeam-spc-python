from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.linux_backup_target_target_type import LinuxBackupTargetTargetType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.linux_backup_server_settings import LinuxBackupServerSettings
    from ..models.linux_shared_folder_target import LinuxSharedFolderTarget


T = TypeVar("T", bound="LinuxBackupTarget")


@_attrs_define
class LinuxBackupTarget:
    """
    Attributes:
        target_type (LinuxBackupTargetTargetType): Target location for the created backup.
        local_path (None | str | Unset): Path to the folder where backup files must be stored.
            > Required for the `LocalFolder` target location.
        shared_folder (LinuxSharedFolderTarget | None | Unset): Shared folder settings.
            > Required for the `SharedFolder` target location.
        backup_repository (LinuxBackupServerSettings | None | Unset): Veeam Backup & Replication repository settings.
            > Required for the `BackupRepository` target location.'
        enable_deleted_files_retention (bool | Unset): Defines whether the deleted backup files must be removed after a
            specific time period. Default: False.
        remove_deleted_items_data_after (int | Unset): Number of days for which the deleted backup files are stored.
            Default: 30.
    """

    target_type: LinuxBackupTargetTargetType
    local_path: None | str | Unset = UNSET
    shared_folder: LinuxSharedFolderTarget | None | Unset = UNSET
    backup_repository: LinuxBackupServerSettings | None | Unset = UNSET
    enable_deleted_files_retention: bool | Unset = False
    remove_deleted_items_data_after: int | Unset = 30
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.linux_backup_server_settings import LinuxBackupServerSettings
        from ..models.linux_shared_folder_target import LinuxSharedFolderTarget

        target_type = self.target_type.value

        local_path: None | str | Unset
        if isinstance(self.local_path, Unset):
            local_path = UNSET
        else:
            local_path = self.local_path

        shared_folder: dict[str, Any] | None | Unset
        if isinstance(self.shared_folder, Unset):
            shared_folder = UNSET
        elif isinstance(self.shared_folder, LinuxSharedFolderTarget):
            shared_folder = self.shared_folder.to_dict()
        else:
            shared_folder = self.shared_folder

        backup_repository: dict[str, Any] | None | Unset
        if isinstance(self.backup_repository, Unset):
            backup_repository = UNSET
        elif isinstance(self.backup_repository, LinuxBackupServerSettings):
            backup_repository = self.backup_repository.to_dict()
        else:
            backup_repository = self.backup_repository

        enable_deleted_files_retention = self.enable_deleted_files_retention

        remove_deleted_items_data_after = self.remove_deleted_items_data_after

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
        if enable_deleted_files_retention is not UNSET:
            field_dict["enableDeletedFilesRetention"] = enable_deleted_files_retention
        if remove_deleted_items_data_after is not UNSET:
            field_dict["removeDeletedItemsDataAfter"] = remove_deleted_items_data_after

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.linux_backup_server_settings import LinuxBackupServerSettings
        from ..models.linux_shared_folder_target import LinuxSharedFolderTarget

        d = dict(src_dict)
        target_type = LinuxBackupTargetTargetType(d.pop("targetType"))

        def _parse_local_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        local_path = _parse_local_path(d.pop("localPath", UNSET))

        def _parse_shared_folder(
            data: object,
        ) -> LinuxSharedFolderTarget | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                shared_folder_type_0 = LinuxSharedFolderTarget.from_dict(data)

                return shared_folder_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxSharedFolderTarget | None | Unset, data)

        shared_folder = _parse_shared_folder(d.pop("sharedFolder", UNSET))

        def _parse_backup_repository(
            data: object,
        ) -> LinuxBackupServerSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backup_repository_type_0 = LinuxBackupServerSettings.from_dict(data)

                return backup_repository_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxBackupServerSettings | None | Unset, data)

        backup_repository = _parse_backup_repository(d.pop("backupRepository", UNSET))

        enable_deleted_files_retention = d.pop("enableDeletedFilesRetention", UNSET)

        remove_deleted_items_data_after = d.pop("removeDeletedItemsDataAfter", UNSET)

        linux_backup_target = cls(
            target_type=target_type,
            local_path=local_path,
            shared_folder=shared_folder,
            backup_repository=backup_repository,
            enable_deleted_files_retention=enable_deleted_files_retention,
            remove_deleted_items_data_after=remove_deleted_items_data_after,
        )

        linux_backup_target.additional_properties = d
        return linux_backup_target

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
