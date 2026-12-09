from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.discovery_rule_filter import DiscoveryRuleFilter
    from ..models.discovery_rule_notification_settings import (
        DiscoveryRuleNotificationSettings,
    )
    from ..models.discovery_rule_schedule_settings import DiscoveryRuleScheduleSettings
    from ..models.linux_discovery_credentials_input import (
        LinuxDiscoveryCredentialsInput,
    )
    from ..models.linux_discovery_rule_deployment_settings import (
        LinuxDiscoveryRuleDeploymentSettings,
    )


T = TypeVar("T", bound="LinuxCustomDiscoveryRuleInput")


@_attrs_define
class LinuxCustomDiscoveryRuleInput:
    """
    Example:
        {'name': 'Linux Custom Rule', 'masterAgentUid': 'da463bea-d186-4a14-b809-4aba366b03e8', 'hosts': ['r2val'],
            'credentials': [{'username': 'root', 'password': 'Password1', 'priority': 0, 'description': None, 'sshPort': 22,
            'elevateAccountPrivileges': False, 'addAccountToSudoersFile': False, 'useSuIfsudoFails': False, 'rootPassword':
            '1', 'sshPrivateKey': None, 'passphrase': None, 'type': 'LinuxBased'}], 'filter': None, 'notificationSettings':
            None, 'deploymentSettings': None, 'scheduleSettings': {'scheduleType': 'NotScheduled', 'timeZone': None,
            'dailyScheduleSettings': None, 'monthlyScheduleSettings': None, 'periodicalScheduleSettings': None}}

    Attributes:
        name (str): Name of a discovery rule.
        master_agent_uid (UUID): UID assigned to a management agent.
        hosts (list[str]): Array of IP addresses or DNS names of computers on which Veeam Agent for Linux is deployed.
        credentials (list[LinuxDiscoveryCredentialsInput]): Credentials required to access discovered computers.
        filter_ (DiscoveryRuleFilter | None | Unset): Discovery filter.
        notification_settings (DiscoveryRuleNotificationSettings | None | Unset): Settings configured for email
            notifications about discovery results.
        deployment_settings (LinuxDiscoveryRuleDeploymentSettings | None | Unset): Settings configured for Veeam backup
            agent deployment.
        schedule_settings (DiscoveryRuleScheduleSettings | None | Unset): Discovery scheduling settings.
    """

    name: str
    master_agent_uid: UUID
    hosts: list[str]
    credentials: list[LinuxDiscoveryCredentialsInput]
    filter_: DiscoveryRuleFilter | None | Unset = UNSET
    notification_settings: DiscoveryRuleNotificationSettings | None | Unset = UNSET
    deployment_settings: LinuxDiscoveryRuleDeploymentSettings | None | Unset = UNSET
    schedule_settings: DiscoveryRuleScheduleSettings | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.discovery_rule_filter import DiscoveryRuleFilter
        from ..models.discovery_rule_notification_settings import (
            DiscoveryRuleNotificationSettings,
        )
        from ..models.discovery_rule_schedule_settings import (
            DiscoveryRuleScheduleSettings,
        )
        from ..models.linux_discovery_rule_deployment_settings import (
            LinuxDiscoveryRuleDeploymentSettings,
        )

        name = self.name

        master_agent_uid = str(self.master_agent_uid)

        hosts = self.hosts

        credentials = []
        for credentials_item_data in self.credentials:
            credentials_item = credentials_item_data.to_dict()
            credentials.append(credentials_item)

        filter_: dict[str, Any] | None | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        elif isinstance(self.filter_, DiscoveryRuleFilter):
            filter_ = self.filter_.to_dict()
        else:
            filter_ = self.filter_

        notification_settings: dict[str, Any] | None | Unset
        if isinstance(self.notification_settings, Unset):
            notification_settings = UNSET
        elif isinstance(self.notification_settings, DiscoveryRuleNotificationSettings):
            notification_settings = self.notification_settings.to_dict()
        else:
            notification_settings = self.notification_settings

        deployment_settings: dict[str, Any] | None | Unset
        if isinstance(self.deployment_settings, Unset):
            deployment_settings = UNSET
        elif isinstance(self.deployment_settings, LinuxDiscoveryRuleDeploymentSettings):
            deployment_settings = self.deployment_settings.to_dict()
        else:
            deployment_settings = self.deployment_settings

        schedule_settings: dict[str, Any] | None | Unset
        if isinstance(self.schedule_settings, Unset):
            schedule_settings = UNSET
        elif isinstance(self.schedule_settings, DiscoveryRuleScheduleSettings):
            schedule_settings = self.schedule_settings.to_dict()
        else:
            schedule_settings = self.schedule_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "masterAgentUid": master_agent_uid,
                "hosts": hosts,
                "credentials": credentials,
            }
        )
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if notification_settings is not UNSET:
            field_dict["notificationSettings"] = notification_settings
        if deployment_settings is not UNSET:
            field_dict["deploymentSettings"] = deployment_settings
        if schedule_settings is not UNSET:
            field_dict["scheduleSettings"] = schedule_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.discovery_rule_filter import DiscoveryRuleFilter
        from ..models.discovery_rule_notification_settings import (
            DiscoveryRuleNotificationSettings,
        )
        from ..models.discovery_rule_schedule_settings import (
            DiscoveryRuleScheduleSettings,
        )
        from ..models.linux_discovery_credentials_input import (
            LinuxDiscoveryCredentialsInput,
        )
        from ..models.linux_discovery_rule_deployment_settings import (
            LinuxDiscoveryRuleDeploymentSettings,
        )

        d = dict(src_dict)
        name = d.pop("name")

        master_agent_uid = UUID(d.pop("masterAgentUid"))

        hosts = cast(list[str], d.pop("hosts"))

        credentials = []
        _credentials = d.pop("credentials")
        for credentials_item_data in _credentials:
            credentials_item = LinuxDiscoveryCredentialsInput.from_dict(
                credentials_item_data
            )

            credentials.append(credentials_item)

        def _parse_filter_(data: object) -> DiscoveryRuleFilter | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                filter_type_0 = DiscoveryRuleFilter.from_dict(data)

                return filter_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DiscoveryRuleFilter | None | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        def _parse_notification_settings(
            data: object,
        ) -> DiscoveryRuleNotificationSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                notification_settings_type_0 = (
                    DiscoveryRuleNotificationSettings.from_dict(data)
                )

                return notification_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DiscoveryRuleNotificationSettings | None | Unset, data)

        notification_settings = _parse_notification_settings(
            d.pop("notificationSettings", UNSET)
        )

        def _parse_deployment_settings(
            data: object,
        ) -> LinuxDiscoveryRuleDeploymentSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                deployment_settings_type_0 = (
                    LinuxDiscoveryRuleDeploymentSettings.from_dict(data)
                )

                return deployment_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxDiscoveryRuleDeploymentSettings | None | Unset, data)

        deployment_settings = _parse_deployment_settings(
            d.pop("deploymentSettings", UNSET)
        )

        def _parse_schedule_settings(
            data: object,
        ) -> DiscoveryRuleScheduleSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                schedule_settings_type_0 = DiscoveryRuleScheduleSettings.from_dict(data)

                return schedule_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DiscoveryRuleScheduleSettings | None | Unset, data)

        schedule_settings = _parse_schedule_settings(d.pop("scheduleSettings", UNSET))

        linux_custom_discovery_rule_input = cls(
            name=name,
            master_agent_uid=master_agent_uid,
            hosts=hosts,
            credentials=credentials,
            filter_=filter_,
            notification_settings=notification_settings,
            deployment_settings=deployment_settings,
            schedule_settings=schedule_settings,
        )

        linux_custom_discovery_rule_input.additional_properties = d
        return linux_custom_discovery_rule_input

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
