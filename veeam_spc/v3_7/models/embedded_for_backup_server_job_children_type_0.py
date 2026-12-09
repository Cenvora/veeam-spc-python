from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_server_job import BackupServerJob


T = TypeVar("T", bound="EmbeddedForBackupServerJobChildrenType0")


@_attrs_define
class EmbeddedForBackupServerJobChildrenType0:
    """Resource representation of the related Veeam Backup & Replication server job entity.

    Attributes:
        backup_server_job (BackupServerJob | None | Unset): Resource representation of a job.
    """

    backup_server_job: BackupServerJob | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.backup_server_job import BackupServerJob

        backup_server_job: dict[str, Any] | None | Unset
        if isinstance(self.backup_server_job, Unset):
            backup_server_job = UNSET
        elif isinstance(self.backup_server_job, BackupServerJob):
            backup_server_job = self.backup_server_job.to_dict()
        else:
            backup_server_job = self.backup_server_job

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backup_server_job is not UNSET:
            field_dict["backupServerJob"] = backup_server_job

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_server_job import BackupServerJob

        d = dict(src_dict)

        def _parse_backup_server_job(data: object) -> BackupServerJob | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backup_server_job_type_0 = BackupServerJob.from_dict(data)

                return backup_server_job_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupServerJob | None | Unset, data)

        backup_server_job = _parse_backup_server_job(d.pop("backupServerJob", UNSET))

        embedded_for_backup_server_job_children_type_0 = cls(
            backup_server_job=backup_server_job,
        )

        embedded_for_backup_server_job_children_type_0.additional_properties = d
        return embedded_for_backup_server_job_children_type_0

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
