from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_repository import BackupRepository


T = TypeVar("T", bound="EmbeddedForBackupServerRepositoryChildrenType0")


@_attrs_define
class EmbeddedForBackupServerRepositoryChildrenType0:
    """Resource representation of the related backup repository.

    Attributes:
        backup_repository (BackupRepository | None | Unset): Backup repository settings.
    """

    backup_repository: BackupRepository | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.backup_repository import BackupRepository

        backup_repository: dict[str, Any] | None | Unset
        if isinstance(self.backup_repository, Unset):
            backup_repository = UNSET
        elif isinstance(self.backup_repository, BackupRepository):
            backup_repository = self.backup_repository.to_dict()
        else:
            backup_repository = self.backup_repository

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backup_repository is not UNSET:
            field_dict["backupRepository"] = backup_repository

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_repository import BackupRepository

        d = dict(src_dict)

        def _parse_backup_repository(data: object) -> BackupRepository | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backup_repository_type_0 = BackupRepository.from_dict(data)

                return backup_repository_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupRepository | None | Unset, data)

        backup_repository = _parse_backup_repository(d.pop("backupRepository", UNSET))

        embedded_for_backup_server_repository_children_type_0 = cls(
            backup_repository=backup_repository,
        )

        embedded_for_backup_server_repository_children_type_0.additional_properties = d
        return embedded_for_backup_server_repository_children_type_0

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
