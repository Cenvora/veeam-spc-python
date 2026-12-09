from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_server import BackupServer


T = TypeVar("T", bound="EnterpriseManagerBackupServer")


@_attrs_define
class EnterpriseManagerBackupServer:
    """
    Attributes:
        instance_uid (UUID | Unset): UID assigned to a Veeam Backup & Replication server.
        address (str | Unset): DNS name or IP address of a Veeam Backup & Replication server.
        port (int | Unset): Port used by Veeam Backup Service.
        backup_server (BackupServer | None | Unset): Information about a Veeam Backup & Replication server.
            > If management agent is not installed on this server, the property value is `null`.'
    """

    instance_uid: UUID | Unset = UNSET
    address: str | Unset = UNSET
    port: int | Unset = UNSET
    backup_server: BackupServer | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.backup_server import BackupServer

        instance_uid: str | Unset = UNSET
        if not isinstance(self.instance_uid, Unset):
            instance_uid = str(self.instance_uid)

        address = self.address

        port = self.port

        backup_server: dict[str, Any] | None | Unset
        if isinstance(self.backup_server, Unset):
            backup_server = UNSET
        elif isinstance(self.backup_server, BackupServer):
            backup_server = self.backup_server.to_dict()
        else:
            backup_server = self.backup_server

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if instance_uid is not UNSET:
            field_dict["instanceUid"] = instance_uid
        if address is not UNSET:
            field_dict["address"] = address
        if port is not UNSET:
            field_dict["port"] = port
        if backup_server is not UNSET:
            field_dict["backupServer"] = backup_server

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_server import BackupServer

        d = dict(src_dict)
        _instance_uid = d.pop("instanceUid", UNSET)
        instance_uid: UUID | Unset
        if isinstance(_instance_uid, Unset):
            instance_uid = UNSET
        else:
            instance_uid = UUID(_instance_uid)

        address = d.pop("address", UNSET)

        port = d.pop("port", UNSET)

        def _parse_backup_server(data: object) -> BackupServer | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backup_server_type_0 = BackupServer.from_dict(data)

                return backup_server_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupServer | None | Unset, data)

        backup_server = _parse_backup_server(d.pop("backupServer", UNSET))

        enterprise_manager_backup_server = cls(
            instance_uid=instance_uid,
            address=address,
            port=port,
            backup_server=backup_server,
        )

        enterprise_manager_backup_server.additional_properties = d
        return enterprise_manager_backup_server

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
