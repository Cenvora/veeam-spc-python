from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.backup_job_operation_mode_readonly import BackupJobOperationModeReadonly
from ..models.backup_policy_access_mode import BackupPolicyAccessMode
from ..models.backup_policy_mode import BackupPolicyMode
from ..models.backup_policy_system_type import BackupPolicySystemType
from ..models.backup_policy_type import BackupPolicyType
from ..types import UNSET, Unset

T = TypeVar("T", bound="BackupPolicy")


@_attrs_define
class BackupPolicy:
    """
    Example:
        {'instanceUid': 'D80427DD-3F62-4AF3-A206-98ABC24C87E5', 'organizationUid':
            'A41427DD-3F62-4AF3-A206-98ABC24C87E5', 'name': 'Backup Policy X', 'configId': 'CC221975-B409-49B5-8ECE-
            FFFECB13494F', 'description': 'Backup Policy X', 'mode': 'Server', 'operationMode': 'Server', 'type':
            'Provider', 'accessMode': 'Public'}

    Attributes:
        name (str): Backup policy name. Pattern is '^[^$()%]+$' for Windows policy and '^[^~"#%&*:<>?/\\\\{|}.'`]+$' for
            Linux and Mac policies.
        operation_mode (BackupJobOperationModeReadonly): Backup job operation mode.
        access_mode (BackupPolicyAccessMode): Backup policy access mode.
        instance_uid (UUID | Unset): UID assigned to a backup policy.
        organization_uid (UUID | Unset): UID assigned to an organization to whose agents a backup policy is assigned.
        description (str | Unset): Backup policy description.
        config_id (UUID | Unset): System ID assigned to a backup policy configuration.
        mode (BackupPolicyMode | Unset): Backup job operation mode.
            > Property is deprecated. We recommend to use the `operationMode` property.
        type_ (BackupPolicyType | Unset): Backup policy type.
        system_type (BackupPolicySystemType | Unset): Type of guest OS on a managed computer.
        created_by (str | Unset): Name of a company, reseller or service provider that created a backup policy.
        modified_date (datetime.datetime | Unset): Date and time when settings of a backup policy were last modified.
        companies_count (int | Unset): Number of companies to whose Veeam backup agents a policy is assigned.
    """

    name: str
    operation_mode: BackupJobOperationModeReadonly
    access_mode: BackupPolicyAccessMode
    instance_uid: UUID | Unset = UNSET
    organization_uid: UUID | Unset = UNSET
    description: str | Unset = UNSET
    config_id: UUID | Unset = UNSET
    mode: BackupPolicyMode | Unset = UNSET
    type_: BackupPolicyType | Unset = UNSET
    system_type: BackupPolicySystemType | Unset = UNSET
    created_by: str | Unset = UNSET
    modified_date: datetime.datetime | Unset = UNSET
    companies_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        operation_mode = self.operation_mode.value

        access_mode = self.access_mode.value

        instance_uid: str | Unset = UNSET
        if not isinstance(self.instance_uid, Unset):
            instance_uid = str(self.instance_uid)

        organization_uid: str | Unset = UNSET
        if not isinstance(self.organization_uid, Unset):
            organization_uid = str(self.organization_uid)

        description = self.description

        config_id: str | Unset = UNSET
        if not isinstance(self.config_id, Unset):
            config_id = str(self.config_id)

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        system_type: str | Unset = UNSET
        if not isinstance(self.system_type, Unset):
            system_type = self.system_type.value

        created_by = self.created_by

        modified_date: str | Unset = UNSET
        if not isinstance(self.modified_date, Unset):
            modified_date = self.modified_date.isoformat()

        companies_count = self.companies_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "operationMode": operation_mode,
                "accessMode": access_mode,
            }
        )
        if instance_uid is not UNSET:
            field_dict["instanceUid"] = instance_uid
        if organization_uid is not UNSET:
            field_dict["organizationUid"] = organization_uid
        if description is not UNSET:
            field_dict["description"] = description
        if config_id is not UNSET:
            field_dict["configId"] = config_id
        if mode is not UNSET:
            field_dict["mode"] = mode
        if type_ is not UNSET:
            field_dict["type"] = type_
        if system_type is not UNSET:
            field_dict["systemType"] = system_type
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if modified_date is not UNSET:
            field_dict["modifiedDate"] = modified_date
        if companies_count is not UNSET:
            field_dict["companiesCount"] = companies_count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        operation_mode = BackupJobOperationModeReadonly(d.pop("operationMode"))

        access_mode = BackupPolicyAccessMode(d.pop("accessMode"))

        _instance_uid = d.pop("instanceUid", UNSET)
        instance_uid: UUID | Unset
        if isinstance(_instance_uid, Unset):
            instance_uid = UNSET
        else:
            instance_uid = UUID(_instance_uid)

        _organization_uid = d.pop("organizationUid", UNSET)
        organization_uid: UUID | Unset
        if isinstance(_organization_uid, Unset):
            organization_uid = UNSET
        else:
            organization_uid = UUID(_organization_uid)

        description = d.pop("description", UNSET)

        _config_id = d.pop("configId", UNSET)
        config_id: UUID | Unset
        if isinstance(_config_id, Unset):
            config_id = UNSET
        else:
            config_id = UUID(_config_id)

        _mode = d.pop("mode", UNSET)
        mode: BackupPolicyMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = BackupPolicyMode(_mode)

        _type_ = d.pop("type", UNSET)
        type_: BackupPolicyType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = BackupPolicyType(_type_)

        _system_type = d.pop("systemType", UNSET)
        system_type: BackupPolicySystemType | Unset
        if isinstance(_system_type, Unset):
            system_type = UNSET
        else:
            system_type = BackupPolicySystemType(_system_type)

        created_by = d.pop("createdBy", UNSET)

        _modified_date = d.pop("modifiedDate", UNSET)
        modified_date: datetime.datetime | Unset
        if isinstance(_modified_date, Unset):
            modified_date = UNSET
        else:
            modified_date = datetime.datetime.fromisoformat(_modified_date)

        companies_count = d.pop("companiesCount", UNSET)

        backup_policy = cls(
            name=name,
            operation_mode=operation_mode,
            access_mode=access_mode,
            instance_uid=instance_uid,
            organization_uid=organization_uid,
            description=description,
            config_id=config_id,
            mode=mode,
            type_=type_,
            system_type=system_type,
            created_by=created_by,
            modified_date=modified_date,
            companies_count=companies_count,
        )

        backup_policy.additional_properties = d
        return backup_policy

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
