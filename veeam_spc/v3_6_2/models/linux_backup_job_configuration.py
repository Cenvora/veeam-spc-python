from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.linux_backup_source import LinuxBackupSource
    from ..models.linux_backup_storage import LinuxBackupStorage
    from ..models.linux_backup_target import LinuxBackupTarget
    from ..models.linux_gfs_retention_settings import LinuxGfsRetentionSettings
    from ..models.linux_indexing_settings import LinuxIndexingSettings
    from ..models.linux_job_application_aware_processing_settings import (
        LinuxJobApplicationAwareProcessingSettings,
    )
    from ..models.linux_job_retention_settings import LinuxJobRetentionSettings
    from ..models.linux_job_schedule_settings import LinuxJobScheduleSettings
    from ..models.linux_job_script_settings import LinuxJobScriptSettings


T = TypeVar("T", bound="LinuxBackupJobConfiguration")


@_attrs_define
class LinuxBackupJobConfiguration:
    """
    Attributes:
        backup_source (LinuxBackupSource):
        backup_target (LinuxBackupTarget):
        backup_storage (LinuxBackupStorage | Unset):
        indexing_settings (LinuxIndexingSettings | None | Unset): Guest OS indexing settings.
        script_settings (LinuxJobScriptSettings | None | Unset): Execution settings for job and snapshot scripts.
        retention_settings (LinuxJobRetentionSettings | Unset):
        schedule_settings (LinuxJobScheduleSettings | Unset):
        application_aware_processing_settings (LinuxJobApplicationAwareProcessingSettings | None | Unset): Application-
            aware processing settings.
        gfs_retention_settings (LinuxGfsRetentionSettings | None | Unset): GFS retention policy settings for the backup
            job.
            > The null value indicates that GFS retention is disabled. <br>
            > Available only to Veeam Agent for Linux starting from version 6.0.'
    """

    backup_source: LinuxBackupSource
    backup_target: LinuxBackupTarget
    backup_storage: LinuxBackupStorage | Unset = UNSET
    indexing_settings: LinuxIndexingSettings | None | Unset = UNSET
    script_settings: LinuxJobScriptSettings | None | Unset = UNSET
    retention_settings: LinuxJobRetentionSettings | Unset = UNSET
    schedule_settings: LinuxJobScheduleSettings | Unset = UNSET
    application_aware_processing_settings: (
        LinuxJobApplicationAwareProcessingSettings | None | Unset
    ) = UNSET
    gfs_retention_settings: LinuxGfsRetentionSettings | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.linux_gfs_retention_settings import LinuxGfsRetentionSettings
        from ..models.linux_indexing_settings import LinuxIndexingSettings
        from ..models.linux_job_application_aware_processing_settings import (
            LinuxJobApplicationAwareProcessingSettings,
        )
        from ..models.linux_job_script_settings import LinuxJobScriptSettings

        backup_source = self.backup_source.to_dict()

        backup_target = self.backup_target.to_dict()

        backup_storage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.backup_storage, Unset):
            backup_storage = self.backup_storage.to_dict()

        indexing_settings: dict[str, Any] | None | Unset
        if isinstance(self.indexing_settings, Unset):
            indexing_settings = UNSET
        elif isinstance(self.indexing_settings, LinuxIndexingSettings):
            indexing_settings = self.indexing_settings.to_dict()
        else:
            indexing_settings = self.indexing_settings

        script_settings: dict[str, Any] | None | Unset
        if isinstance(self.script_settings, Unset):
            script_settings = UNSET
        elif isinstance(self.script_settings, LinuxJobScriptSettings):
            script_settings = self.script_settings.to_dict()
        else:
            script_settings = self.script_settings

        retention_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.retention_settings, Unset):
            retention_settings = self.retention_settings.to_dict()

        schedule_settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule_settings, Unset):
            schedule_settings = self.schedule_settings.to_dict()

        application_aware_processing_settings: dict[str, Any] | None | Unset
        if isinstance(self.application_aware_processing_settings, Unset):
            application_aware_processing_settings = UNSET
        elif isinstance(
            self.application_aware_processing_settings,
            LinuxJobApplicationAwareProcessingSettings,
        ):
            application_aware_processing_settings = (
                self.application_aware_processing_settings.to_dict()
            )
        else:
            application_aware_processing_settings = (
                self.application_aware_processing_settings
            )

        gfs_retention_settings: dict[str, Any] | None | Unset
        if isinstance(self.gfs_retention_settings, Unset):
            gfs_retention_settings = UNSET
        elif isinstance(self.gfs_retention_settings, LinuxGfsRetentionSettings):
            gfs_retention_settings = self.gfs_retention_settings.to_dict()
        else:
            gfs_retention_settings = self.gfs_retention_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "backupSource": backup_source,
                "backupTarget": backup_target,
            }
        )
        if backup_storage is not UNSET:
            field_dict["backupStorage"] = backup_storage
        if indexing_settings is not UNSET:
            field_dict["indexingSettings"] = indexing_settings
        if script_settings is not UNSET:
            field_dict["scriptSettings"] = script_settings
        if retention_settings is not UNSET:
            field_dict["retentionSettings"] = retention_settings
        if schedule_settings is not UNSET:
            field_dict["scheduleSettings"] = schedule_settings
        if application_aware_processing_settings is not UNSET:
            field_dict["applicationAwareProcessingSettings"] = (
                application_aware_processing_settings
            )
        if gfs_retention_settings is not UNSET:
            field_dict["gfsRetentionSettings"] = gfs_retention_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.linux_backup_source import LinuxBackupSource
        from ..models.linux_backup_storage import LinuxBackupStorage
        from ..models.linux_backup_target import LinuxBackupTarget
        from ..models.linux_gfs_retention_settings import LinuxGfsRetentionSettings
        from ..models.linux_indexing_settings import LinuxIndexingSettings
        from ..models.linux_job_application_aware_processing_settings import (
            LinuxJobApplicationAwareProcessingSettings,
        )
        from ..models.linux_job_retention_settings import LinuxJobRetentionSettings
        from ..models.linux_job_schedule_settings import LinuxJobScheduleSettings
        from ..models.linux_job_script_settings import LinuxJobScriptSettings

        d = dict(src_dict)
        backup_source = LinuxBackupSource.from_dict(d.pop("backupSource"))

        backup_target = LinuxBackupTarget.from_dict(d.pop("backupTarget"))

        _backup_storage = d.pop("backupStorage", UNSET)
        backup_storage: LinuxBackupStorage | Unset
        if isinstance(_backup_storage, Unset):
            backup_storage = UNSET
        else:
            backup_storage = LinuxBackupStorage.from_dict(_backup_storage)

        def _parse_indexing_settings(
            data: object,
        ) -> LinuxIndexingSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                indexing_settings_type_0 = LinuxIndexingSettings.from_dict(data)

                return indexing_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxIndexingSettings | None | Unset, data)

        indexing_settings = _parse_indexing_settings(d.pop("indexingSettings", UNSET))

        def _parse_script_settings(
            data: object,
        ) -> LinuxJobScriptSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                script_settings_type_0 = LinuxJobScriptSettings.from_dict(data)

                return script_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxJobScriptSettings | None | Unset, data)

        script_settings = _parse_script_settings(d.pop("scriptSettings", UNSET))

        _retention_settings = d.pop("retentionSettings", UNSET)
        retention_settings: LinuxJobRetentionSettings | Unset
        if isinstance(_retention_settings, Unset):
            retention_settings = UNSET
        else:
            retention_settings = LinuxJobRetentionSettings.from_dict(
                _retention_settings
            )

        _schedule_settings = d.pop("scheduleSettings", UNSET)
        schedule_settings: LinuxJobScheduleSettings | Unset
        if isinstance(_schedule_settings, Unset):
            schedule_settings = UNSET
        else:
            schedule_settings = LinuxJobScheduleSettings.from_dict(_schedule_settings)

        def _parse_application_aware_processing_settings(
            data: object,
        ) -> LinuxJobApplicationAwareProcessingSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                application_aware_processing_settings_type_0 = (
                    LinuxJobApplicationAwareProcessingSettings.from_dict(data)
                )

                return application_aware_processing_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxJobApplicationAwareProcessingSettings | None | Unset, data)

        application_aware_processing_settings = (
            _parse_application_aware_processing_settings(
                d.pop("applicationAwareProcessingSettings", UNSET)
            )
        )

        def _parse_gfs_retention_settings(
            data: object,
        ) -> LinuxGfsRetentionSettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                gfs_retention_settings_type_0 = LinuxGfsRetentionSettings.from_dict(
                    data
                )

                return gfs_retention_settings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxGfsRetentionSettings | None | Unset, data)

        gfs_retention_settings = _parse_gfs_retention_settings(
            d.pop("gfsRetentionSettings", UNSET)
        )

        linux_backup_job_configuration = cls(
            backup_source=backup_source,
            backup_target=backup_target,
            backup_storage=backup_storage,
            indexing_settings=indexing_settings,
            script_settings=script_settings,
            retention_settings=retention_settings,
            schedule_settings=schedule_settings,
            application_aware_processing_settings=application_aware_processing_settings,
            gfs_retention_settings=gfs_retention_settings,
        )

        linux_backup_job_configuration.additional_properties = d
        return linux_backup_job_configuration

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
