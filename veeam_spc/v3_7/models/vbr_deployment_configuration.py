from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.management_agent_credentials import ManagementAgentCredentials
    from ..models.vbr_deployment_distribution_source import (
        VbrDeploymentDistributionSource,
    )


T = TypeVar("T", bound="VbrDeploymentConfiguration")


@_attrs_define
class VbrDeploymentConfiguration:
    """If the `distribution` and `usePredownloadedIso` properties have the `null` value, the most recent version of Veeam
    Backup & Replication will be downloaded automatically.

        Example:
            {'distribution': {'filePath': '\\\\\\\\tech.local\\\\tech\\\\VSPC\\\\VBR\\\\13\\\\Butler\\\\VeeamBackup&Re
                plication_13.iso', 'userName': 'vspc1\\\\admin', 'password': 'Password1'}, 'usePredownloadedIso': False,
                'answerXml': '<?xml version="1.0" encoding="utf-8"?>\\r\\n<unattendedInstallationConfiguration bundle="VBR"
                mode="upgrade">\\r\\n  <properties>\\r\\n\\r\\n    <!--License agreements-->\\r\\n    <property
                name="ACCEPT_EULA" value="1" />\\r\\n    <property name="ACCEPT_LICENSING_POLICY" value="1" />\\r\\n
                <property name="ACCEPT_THIRDPARTY_LICENSES" value="1" />\\r\\n    <property name="ACCEPT_REQUIRED_SOFTWARE"
                value="1" />\\r\\n\\r\\n    <!--License file-->\\r\\n    <!--property name="VBR_LICENSE_FILE" value=""
                /-->\\r\\n    <property name="VBR_LICENSE_AUTOUPDATE" value="1" />\\r\\n\\r\\n    <!--Service account-->\\r\\n
                <!--property name="VBR_SERVICE_PASSWORD" value="" hidden="1"/-->\\r\\n\\r\\n    <!--Database
                configuration-->\\r\\n    <property name="VBR_SQLSERVER_PASSWORD" value="Password1" hidden="1"/>\\r\\n\\r\\n
                <!--Automatic update settings-->\\r\\n    <property name="VBR_AUTO_UPGRADE" value="1" />\\r\\n\\r\\n
                </properties>\\r\\n</unattendedInstallationConfiguration>\\r\\n', 'allowAutoReboot': True, 'stopAllActivities':
                True, 'useManagementAgentCredentials': False, 'adminCredentials': {'username': 'vspc1\\\\admin', 'password':
                'Password1'}}

        Attributes:
            answer_xml (str): XML string containing installation parameters.
                > To obtain a template of XML string, perform the `GetBackupServerDeploymentConfigurationXml` operation.
            distribution (None | Unset | VbrDeploymentDistributionSource): Path to the Veeam Backup & Replication setup
                file.
            use_predownloaded_iso (bool | None | Unset): Indicates whether the predownloaded Veeam Backup & Replication
                setup file is used for installation.
                > Provided value has higher priority than the `distribution` property value.
            allow_auto_reboot (bool | None | Unset): Indicates whether a server must be automatically rebooted after the
                installation is complete.
            stop_all_activities (bool | None | Unset): Indicates whether all other tasks must be stopped during
                installation. Can be enabled only for update installation.
            use_management_agent_credentials (bool | None | Unset): Indicates whether management agent credentials must be
                used as service account credentials.
                > Provided value has higher priority than the `adminCredentials` property value.
            admin_credentials (ManagementAgentCredentials | None | Unset): Service account credentials.
    """

    answer_xml: str
    distribution: None | Unset | VbrDeploymentDistributionSource = UNSET
    use_predownloaded_iso: bool | None | Unset = UNSET
    allow_auto_reboot: bool | None | Unset = UNSET
    stop_all_activities: bool | None | Unset = UNSET
    use_management_agent_credentials: bool | None | Unset = UNSET
    admin_credentials: ManagementAgentCredentials | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.management_agent_credentials import ManagementAgentCredentials
        from ..models.vbr_deployment_distribution_source import (
            VbrDeploymentDistributionSource,
        )

        answer_xml = self.answer_xml

        distribution: dict[str, Any] | None | Unset
        if isinstance(self.distribution, Unset):
            distribution = UNSET
        elif isinstance(self.distribution, VbrDeploymentDistributionSource):
            distribution = self.distribution.to_dict()
        else:
            distribution = self.distribution

        use_predownloaded_iso: bool | None | Unset
        if isinstance(self.use_predownloaded_iso, Unset):
            use_predownloaded_iso = UNSET
        else:
            use_predownloaded_iso = self.use_predownloaded_iso

        allow_auto_reboot: bool | None | Unset
        if isinstance(self.allow_auto_reboot, Unset):
            allow_auto_reboot = UNSET
        else:
            allow_auto_reboot = self.allow_auto_reboot

        stop_all_activities: bool | None | Unset
        if isinstance(self.stop_all_activities, Unset):
            stop_all_activities = UNSET
        else:
            stop_all_activities = self.stop_all_activities

        use_management_agent_credentials: bool | None | Unset
        if isinstance(self.use_management_agent_credentials, Unset):
            use_management_agent_credentials = UNSET
        else:
            use_management_agent_credentials = self.use_management_agent_credentials

        admin_credentials: dict[str, Any] | None | Unset
        if isinstance(self.admin_credentials, Unset):
            admin_credentials = UNSET
        elif isinstance(self.admin_credentials, ManagementAgentCredentials):
            admin_credentials = self.admin_credentials.to_dict()
        else:
            admin_credentials = self.admin_credentials

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "answerXml": answer_xml,
            }
        )
        if distribution is not UNSET:
            field_dict["distribution"] = distribution
        if use_predownloaded_iso is not UNSET:
            field_dict["usePredownloadedIso"] = use_predownloaded_iso
        if allow_auto_reboot is not UNSET:
            field_dict["allowAutoReboot"] = allow_auto_reboot
        if stop_all_activities is not UNSET:
            field_dict["stopAllActivities"] = stop_all_activities
        if use_management_agent_credentials is not UNSET:
            field_dict["useManagementAgentCredentials"] = (
                use_management_agent_credentials
            )
        if admin_credentials is not UNSET:
            field_dict["adminCredentials"] = admin_credentials

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.management_agent_credentials import ManagementAgentCredentials
        from ..models.vbr_deployment_distribution_source import (
            VbrDeploymentDistributionSource,
        )

        d = dict(src_dict)
        answer_xml = d.pop("answerXml")

        def _parse_distribution(
            data: object,
        ) -> None | Unset | VbrDeploymentDistributionSource:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                distribution_type_0 = VbrDeploymentDistributionSource.from_dict(data)

                return distribution_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VbrDeploymentDistributionSource, data)

        distribution = _parse_distribution(d.pop("distribution", UNSET))

        def _parse_use_predownloaded_iso(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_predownloaded_iso = _parse_use_predownloaded_iso(
            d.pop("usePredownloadedIso", UNSET)
        )

        def _parse_allow_auto_reboot(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_auto_reboot = _parse_allow_auto_reboot(d.pop("allowAutoReboot", UNSET))

        def _parse_stop_all_activities(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        stop_all_activities = _parse_stop_all_activities(
            d.pop("stopAllActivities", UNSET)
        )

        def _parse_use_management_agent_credentials(
            data: object,
        ) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_management_agent_credentials = _parse_use_management_agent_credentials(
            d.pop("useManagementAgentCredentials", UNSET)
        )

        def _parse_admin_credentials(
            data: object,
        ) -> ManagementAgentCredentials | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                admin_credentials_type_0 = ManagementAgentCredentials.from_dict(data)

                return admin_credentials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ManagementAgentCredentials | None | Unset, data)

        admin_credentials = _parse_admin_credentials(d.pop("adminCredentials", UNSET))

        vbr_deployment_configuration = cls(
            answer_xml=answer_xml,
            distribution=distribution,
            use_predownloaded_iso=use_predownloaded_iso,
            allow_auto_reboot=allow_auto_reboot,
            stop_all_activities=stop_all_activities,
            use_management_agent_credentials=use_management_agent_credentials,
            admin_credentials=admin_credentials,
        )

        vbr_deployment_configuration.additional_properties = d
        return vbr_deployment_configuration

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
