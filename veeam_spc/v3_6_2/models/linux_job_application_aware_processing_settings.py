from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.linux_my_sql_application_aware_processing_settings import (
        LinuxMySqlApplicationAwareProcessingSettings,
    )
    from ..models.linux_oracle_application_aware_processing_settings import (
        LinuxOracleApplicationAwareProcessingSettings,
    )
    from ..models.linux_postgre_sql_application_aware_processing_settings import (
        LinuxPostgreSqlApplicationAwareProcessingSettings,
    )


T = TypeVar("T", bound="LinuxJobApplicationAwareProcessingSettings")


@_attrs_define
class LinuxJobApplicationAwareProcessingSettings:
    """
    Attributes:
        oracle_aap_settings (LinuxOracleApplicationAwareProcessingSettings | None | Unset): Archived log handling
            settings for Oracle database.
        my_sql_aap_settings (LinuxMySqlApplicationAwareProcessingSettings | None | Unset): MySQL database processing
            settings.
        postgre_sql_aap_settings (LinuxPostgreSqlApplicationAwareProcessingSettings | None | Unset): PostgreSQL database
            processing settings.
    """

    oracle_aap_settings: (
        LinuxOracleApplicationAwareProcessingSettings | None | Unset
    ) = UNSET
    my_sql_aap_settings: LinuxMySqlApplicationAwareProcessingSettings | None | Unset = (
        UNSET
    )
    postgre_sql_aap_settings: (
        LinuxPostgreSqlApplicationAwareProcessingSettings | None | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.linux_my_sql_application_aware_processing_settings import (
            LinuxMySqlApplicationAwareProcessingSettings,
        )
        from ..models.linux_oracle_application_aware_processing_settings import (
            LinuxOracleApplicationAwareProcessingSettings,
        )
        from ..models.linux_postgre_sql_application_aware_processing_settings import (
            LinuxPostgreSqlApplicationAwareProcessingSettings,
        )

        oracle_aap_settings: dict[str, Any] | None | Unset
        if isinstance(self.oracle_aap_settings, Unset):
            oracle_aap_settings = UNSET
        elif isinstance(
            self.oracle_aap_settings, LinuxOracleApplicationAwareProcessingSettings
        ):
            oracle_aap_settings = self.oracle_aap_settings.to_dict()
        else:
            oracle_aap_settings = self.oracle_aap_settings

        my_sql_aap_settings: dict[str, Any] | None | Unset
        if isinstance(self.my_sql_aap_settings, Unset):
            my_sql_aap_settings = UNSET
        elif isinstance(
            self.my_sql_aap_settings, LinuxMySqlApplicationAwareProcessingSettings
        ):
            my_sql_aap_settings = self.my_sql_aap_settings.to_dict()
        else:
            my_sql_aap_settings = self.my_sql_aap_settings

        postgre_sql_aap_settings: dict[str, Any] | None | Unset
        if isinstance(self.postgre_sql_aap_settings, Unset):
            postgre_sql_aap_settings = UNSET
        elif isinstance(
            self.postgre_sql_aap_settings,
            LinuxPostgreSqlApplicationAwareProcessingSettings,
        ):
            postgre_sql_aap_settings = self.postgre_sql_aap_settings.to_dict()
        else:
            postgre_sql_aap_settings = self.postgre_sql_aap_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if oracle_aap_settings is not UNSET:
            field_dict["oracleAapSettings"] = oracle_aap_settings
        if my_sql_aap_settings is not UNSET:
            field_dict["mySqlAapSettings"] = my_sql_aap_settings
        if postgre_sql_aap_settings is not UNSET:
            field_dict["postgreSqlAapSettings"] = postgre_sql_aap_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.linux_my_sql_application_aware_processing_settings import (
            LinuxMySqlApplicationAwareProcessingSettings,
        )
        from ..models.linux_oracle_application_aware_processing_settings import (
            LinuxOracleApplicationAwareProcessingSettings,
        )
        from ..models.linux_postgre_sql_application_aware_processing_settings import (
            LinuxPostgreSqlApplicationAwareProcessingSettings,
        )

        d = dict(src_dict)

        def _parse_oracle_aap_settings(
            data: object,
        ) -> LinuxOracleApplicationAwareProcessingSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                oracle_aap_settings_type_0 = (
                    LinuxOracleApplicationAwareProcessingSettings.from_dict(data)
                )

                return oracle_aap_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                LinuxOracleApplicationAwareProcessingSettings | None | Unset, data
            )

        oracle_aap_settings = _parse_oracle_aap_settings(
            d.pop("oracleAapSettings", UNSET)
        )

        def _parse_my_sql_aap_settings(
            data: object,
        ) -> LinuxMySqlApplicationAwareProcessingSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                my_sql_aap_settings_type_0 = (
                    LinuxMySqlApplicationAwareProcessingSettings.from_dict(data)
                )

                return my_sql_aap_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                LinuxMySqlApplicationAwareProcessingSettings | None | Unset, data
            )

        my_sql_aap_settings = _parse_my_sql_aap_settings(
            d.pop("mySqlAapSettings", UNSET)
        )

        def _parse_postgre_sql_aap_settings(
            data: object,
        ) -> LinuxPostgreSqlApplicationAwareProcessingSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                postgre_sql_aap_settings_type_0 = (
                    LinuxPostgreSqlApplicationAwareProcessingSettings.from_dict(data)
                )

                return postgre_sql_aap_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                LinuxPostgreSqlApplicationAwareProcessingSettings | None | Unset, data
            )

        postgre_sql_aap_settings = _parse_postgre_sql_aap_settings(
            d.pop("postgreSqlAapSettings", UNSET)
        )

        linux_job_application_aware_processing_settings = cls(
            oracle_aap_settings=oracle_aap_settings,
            my_sql_aap_settings=my_sql_aap_settings,
            postgre_sql_aap_settings=postgre_sql_aap_settings,
        )

        linux_job_application_aware_processing_settings.additional_properties = d
        return linux_job_application_aware_processing_settings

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
