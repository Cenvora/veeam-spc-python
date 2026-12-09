from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.linux_oracle_application_aware_processing_settings_processing_type import (
    LinuxOracleApplicationAwareProcessingSettingsProcessingType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.linux_base_credentials import LinuxBaseCredentials
    from ..models.linux_oracle_archived_logs_truncation_config import (
        LinuxOracleArchivedLogsTruncationConfig,
    )


T = TypeVar("T", bound="LinuxOracleApplicationAwareProcessingSettings")


@_attrs_define
class LinuxOracleApplicationAwareProcessingSettings:
    """
    Attributes:
        processing_type (LinuxOracleApplicationAwareProcessingSettingsProcessingType | Unset): Processing type. Default:
            LinuxOracleApplicationAwareProcessingSettingsProcessingType.DISABLEPROCESS.
        credentials (LinuxBaseCredentials | None | Unset): Credentials of a user account that Veeam Agent for Linux must
            use to connect to the Oracle database.
        truncation_config (LinuxOracleArchivedLogsTruncationConfig | None | Unset): Archived log processing settings.
        use_oracle_credentials (bool | Unset): Indicates whether the Oracle account credentials must be used. Default:
            False.
    """

    processing_type: (
        LinuxOracleApplicationAwareProcessingSettingsProcessingType | Unset
    ) = LinuxOracleApplicationAwareProcessingSettingsProcessingType.DISABLEPROCESS
    credentials: LinuxBaseCredentials | None | Unset = UNSET
    truncation_config: LinuxOracleArchivedLogsTruncationConfig | None | Unset = UNSET
    use_oracle_credentials: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.linux_base_credentials import LinuxBaseCredentials
        from ..models.linux_oracle_archived_logs_truncation_config import (
            LinuxOracleArchivedLogsTruncationConfig,
        )

        processing_type: str | Unset = UNSET
        if not isinstance(self.processing_type, Unset):
            processing_type = self.processing_type.value

        credentials: dict[str, Any] | None | Unset
        if isinstance(self.credentials, Unset):
            credentials = UNSET
        elif isinstance(self.credentials, LinuxBaseCredentials):
            credentials = self.credentials.to_dict()
        else:
            credentials = self.credentials

        truncation_config: dict[str, Any] | None | Unset
        if isinstance(self.truncation_config, Unset):
            truncation_config = UNSET
        elif isinstance(
            self.truncation_config, LinuxOracleArchivedLogsTruncationConfig
        ):
            truncation_config = self.truncation_config.to_dict()
        else:
            truncation_config = self.truncation_config

        use_oracle_credentials = self.use_oracle_credentials

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if processing_type is not UNSET:
            field_dict["processingType"] = processing_type
        if credentials is not UNSET:
            field_dict["credentials"] = credentials
        if truncation_config is not UNSET:
            field_dict["truncationConfig"] = truncation_config
        if use_oracle_credentials is not UNSET:
            field_dict["useOracleCredentials"] = use_oracle_credentials

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.linux_base_credentials import LinuxBaseCredentials
        from ..models.linux_oracle_archived_logs_truncation_config import (
            LinuxOracleArchivedLogsTruncationConfig,
        )

        d = dict(src_dict)
        _processing_type = d.pop("processingType", UNSET)
        processing_type: (
            LinuxOracleApplicationAwareProcessingSettingsProcessingType | Unset
        )
        if isinstance(_processing_type, Unset):
            processing_type = UNSET
        else:
            processing_type = (
                LinuxOracleApplicationAwareProcessingSettingsProcessingType(
                    _processing_type
                )
            )

        def _parse_credentials(data: object) -> LinuxBaseCredentials | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credentials_type_0 = LinuxBaseCredentials.from_dict(data)

                return credentials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxBaseCredentials | None | Unset, data)

        credentials = _parse_credentials(d.pop("credentials", UNSET))

        def _parse_truncation_config(
            data: object,
        ) -> LinuxOracleArchivedLogsTruncationConfig | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                truncation_config_type_0 = (
                    LinuxOracleArchivedLogsTruncationConfig.from_dict(data)
                )

                return truncation_config_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxOracleArchivedLogsTruncationConfig | None | Unset, data)

        truncation_config = _parse_truncation_config(d.pop("truncationConfig", UNSET))

        use_oracle_credentials = d.pop("useOracleCredentials", UNSET)

        linux_oracle_application_aware_processing_settings = cls(
            processing_type=processing_type,
            credentials=credentials,
            truncation_config=truncation_config,
            use_oracle_credentials=use_oracle_credentials,
        )

        linux_oracle_application_aware_processing_settings.additional_properties = d
        return linux_oracle_application_aware_processing_settings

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
