from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_agent_settings import BackupAgentSettings
    from ..models.domain_credentials import DomainCredentials


T = TypeVar("T", bound="DeploymentConfiguration")


@_attrs_define
class DeploymentConfiguration:
    """
    Example:
        {'backupPolicyUid': '70069387-2799-489b-9592-4b11c55012d7', 'allowAutoRebootIfNeeded': True,
            'setReadOnlyAccess': True, 'installCbtDriver': False, 'credentials': None, 'backupAgentSettings': None}

    Attributes:
        backup_policy_uid (None | Unset | UUID): UID of a backup policy that must be assigned to Veeam backup agent.
        allow_auto_reboot_if_needed (bool | Unset): Indicates whether system reboot is allowed. Default: False.
        set_read_only_access (bool | Unset): Indicates whether the read-only access mode is enabled for Veeam backup
            agents. Default: True.
        install_cbt_driver (bool | Unset): Indicates whether CBT driver is installed during agent deployment. Default:
            False.
        credentials (DomainCredentials | None | Unset): Credentials required to access discovered computers.
        backup_agent_settings (BackupAgentSettings | None | Unset): Veeam backup agent global settings.
    """

    backup_policy_uid: None | Unset | UUID = UNSET
    allow_auto_reboot_if_needed: bool | Unset = False
    set_read_only_access: bool | Unset = True
    install_cbt_driver: bool | Unset = False
    credentials: DomainCredentials | None | Unset = UNSET
    backup_agent_settings: BackupAgentSettings | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.backup_agent_settings import BackupAgentSettings
        from ..models.domain_credentials import DomainCredentials

        backup_policy_uid: None | str | Unset
        if isinstance(self.backup_policy_uid, Unset):
            backup_policy_uid = UNSET
        elif isinstance(self.backup_policy_uid, UUID):
            backup_policy_uid = str(self.backup_policy_uid)
        else:
            backup_policy_uid = self.backup_policy_uid

        allow_auto_reboot_if_needed = self.allow_auto_reboot_if_needed

        set_read_only_access = self.set_read_only_access

        install_cbt_driver = self.install_cbt_driver

        credentials: dict[str, Any] | None | Unset
        if isinstance(self.credentials, Unset):
            credentials = UNSET
        elif isinstance(self.credentials, DomainCredentials):
            credentials = self.credentials.to_dict()
        else:
            credentials = self.credentials

        backup_agent_settings: dict[str, Any] | None | Unset
        if isinstance(self.backup_agent_settings, Unset):
            backup_agent_settings = UNSET
        elif isinstance(self.backup_agent_settings, BackupAgentSettings):
            backup_agent_settings = self.backup_agent_settings.to_dict()
        else:
            backup_agent_settings = self.backup_agent_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backup_policy_uid is not UNSET:
            field_dict["backupPolicyUid"] = backup_policy_uid
        if allow_auto_reboot_if_needed is not UNSET:
            field_dict["allowAutoRebootIfNeeded"] = allow_auto_reboot_if_needed
        if set_read_only_access is not UNSET:
            field_dict["setReadOnlyAccess"] = set_read_only_access
        if install_cbt_driver is not UNSET:
            field_dict["installCbtDriver"] = install_cbt_driver
        if credentials is not UNSET:
            field_dict["credentials"] = credentials
        if backup_agent_settings is not UNSET:
            field_dict["backupAgentSettings"] = backup_agent_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_agent_settings import BackupAgentSettings
        from ..models.domain_credentials import DomainCredentials

        d = dict(src_dict)

        def _parse_backup_policy_uid(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                backup_policy_uid_type_0 = UUID(data)

                return backup_policy_uid_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        backup_policy_uid = _parse_backup_policy_uid(d.pop("backupPolicyUid", UNSET))

        allow_auto_reboot_if_needed = d.pop("allowAutoRebootIfNeeded", UNSET)

        set_read_only_access = d.pop("setReadOnlyAccess", UNSET)

        install_cbt_driver = d.pop("installCbtDriver", UNSET)

        def _parse_credentials(data: object) -> DomainCredentials | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credentials_type_0 = DomainCredentials.from_dict(data)

                return credentials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DomainCredentials | None | Unset, data)

        credentials = _parse_credentials(d.pop("credentials", UNSET))

        def _parse_backup_agent_settings(
            data: object,
        ) -> BackupAgentSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                backup_agent_settings_type_0 = BackupAgentSettings.from_dict(data)

                return backup_agent_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BackupAgentSettings | None | Unset, data)

        backup_agent_settings = _parse_backup_agent_settings(
            d.pop("backupAgentSettings", UNSET)
        )

        deployment_configuration = cls(
            backup_policy_uid=backup_policy_uid,
            allow_auto_reboot_if_needed=allow_auto_reboot_if_needed,
            set_read_only_access=set_read_only_access,
            install_cbt_driver=install_cbt_driver,
            credentials=credentials,
            backup_agent_settings=backup_agent_settings,
        )

        deployment_configuration.additional_properties = d
        return deployment_configuration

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
