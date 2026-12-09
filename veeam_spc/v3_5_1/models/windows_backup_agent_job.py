from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.windows_backup_agent_job_backup_mode import (
    WindowsBackupAgentJobBackupMode,
)
from ..models.windows_backup_agent_job_operation_mode import (
    WindowsBackupAgentJobOperationMode,
)
from ..models.windows_backup_agent_job_schedule_events_item import (
    WindowsBackupAgentJobScheduleEventsItem,
)
from ..models.windows_backup_agent_job_schedule_type import (
    WindowsBackupAgentJobScheduleType,
)
from ..models.windows_backup_agent_job_status import WindowsBackupAgentJobStatus
from ..models.windows_backup_agent_job_target_type import (
    WindowsBackupAgentJobTargetType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="WindowsBackupAgentJob")


@_attrs_define
class WindowsBackupAgentJob:
    """
    Example:
        {'backupAgentUid': 'CCEB5975-B409-49B5-8ECE-FFFECB13494F', 'name': 'VAW job 2 Cloud', 'configUid':
            'AF097BD3-4AE9-4841-8152-8FF5CC703EAB', 'status': 'Success', 'operationMode': 'Server', 'backupMode': 'File',
            'destination': '\\\\\\\\share\\\\backup\\\\test', 'restorePoints': 4, 'lastRun': datetime.datetime(2018, 11, 1,
            11, 35, tzinfo=datetime.timezone(datetime.timedelta(seconds=3600), '+01:00')), 'lastEndTime':
            datetime.datetime(2018, 11, 1, 11, 45, tzinfo=datetime.timezone(datetime.timedelta(seconds=3600), '+01:00')),
            'lastDuration': 600, 'nextRun': datetime.datetime(2018, 12, 1, 11, 35,
            tzinfo=datetime.timezone(datetime.timedelta(seconds=3600), '+01:00')), 'avgDuration': 575, 'targetType':
            'Local', 'isEnabled': True, 'schedulingType': 'Periodically', 'failureMessage': '', 'lastModifiedDate':
            datetime.datetime(2018, 11, 1, 11, 45, tzinfo=datetime.timezone(datetime.timedelta(seconds=3600), '+01:00')),
            'lastModifiedBy': 'someuser', 'backedUpSize': 12550788}

    Attributes:
        status (WindowsBackupAgentJobStatus): Status of the latest job session.
            > Can be changed to `Running` or `Stopping` using the PATCH endpoint.
        instance_uid (UUID | Unset): UID assigned to a Veeam Agent for Microsoft Windows job.
        backup_agent_uid (UUID | Unset): UID assigned to a Veeam Agent for Microsoft Windows.
        organization_uid (UUID | Unset): UID assigned to an organization.
        name (str | Unset): Name of a Veeam Agent for Microsoft Windows job.
        config_uid (UUID | Unset): UID assigned to a backup job configuration.
        backup_policy_uid (UUID | Unset): UID of a backup policy assigned to a Veeam Agent for Microsoft Windows.
        backup_policy_failure_message (str | Unset): Message that is displayed in case a backup policy job fails.
        operation_mode (WindowsBackupAgentJobOperationMode | Unset): Operation mode of a Veeam Agent for Microsoft
            Windows.
        destination (str | Unset): Location where backup files for a Veeam Agent for Microsoft Windows reside.
        restore_points (int | Unset): Number of restore points.
        last_run (datetime.datetime | Unset): Date and time when the latest job session started.
        last_end_time (datetime.datetime | Unset): Date and time when the latest job session finished.
        last_duration (int | Unset): Duration of the latest backup job session, in seconds.
        next_run (datetime.datetime | Unset): Date and time of the next scheduled backup job session.
        avg_duration (int | Unset): Average duration of a backup job session, in seconds.
        backup_mode (WindowsBackupAgentJobBackupMode | Unset): Type of backup operation mode.
        target_type (WindowsBackupAgentJobTargetType | Unset): Type of a location where backup files for a Veeam Agent
            for Microsoft Windows reside.
        is_enabled (bool | Unset): Indicates whether a job schedule is enabled.
            > Can be changed using the PATCH endpoint.
        schedule_type (WindowsBackupAgentJobScheduleType | Unset): Type of schedule configured for the job.
        schedule_events (list[WindowsBackupAgentJobScheduleEventsItem] | Unset): Events that trigger the backup job
            launch.
        last_modified_date (datetime.datetime | Unset): Date and time when settings of the backup job were last
            modified.
        last_modified_by (str | Unset): Name of the user who last modified job settings.
        failure_message (str | Unset): Message that is displayed in case a backup job fails.
        backed_up_size (int | Unset): Total size of all restore points, in bytes.
        free_space (int | Unset): Amount of free space available on the target repository.
            > If the job has never been run, the property value is `null`.
    """

    status: WindowsBackupAgentJobStatus
    instance_uid: UUID | Unset = UNSET
    backup_agent_uid: UUID | Unset = UNSET
    organization_uid: UUID | Unset = UNSET
    name: str | Unset = UNSET
    config_uid: UUID | Unset = UNSET
    backup_policy_uid: UUID | Unset = UNSET
    backup_policy_failure_message: str | Unset = UNSET
    operation_mode: WindowsBackupAgentJobOperationMode | Unset = UNSET
    destination: str | Unset = UNSET
    restore_points: int | Unset = UNSET
    last_run: datetime.datetime | Unset = UNSET
    last_end_time: datetime.datetime | Unset = UNSET
    last_duration: int | Unset = UNSET
    next_run: datetime.datetime | Unset = UNSET
    avg_duration: int | Unset = UNSET
    backup_mode: WindowsBackupAgentJobBackupMode | Unset = UNSET
    target_type: WindowsBackupAgentJobTargetType | Unset = UNSET
    is_enabled: bool | Unset = UNSET
    schedule_type: WindowsBackupAgentJobScheduleType | Unset = UNSET
    schedule_events: list[WindowsBackupAgentJobScheduleEventsItem] | Unset = UNSET
    last_modified_date: datetime.datetime | Unset = UNSET
    last_modified_by: str | Unset = UNSET
    failure_message: str | Unset = UNSET
    backed_up_size: int | Unset = UNSET
    free_space: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        instance_uid: str | Unset = UNSET
        if not isinstance(self.instance_uid, Unset):
            instance_uid = str(self.instance_uid)

        backup_agent_uid: str | Unset = UNSET
        if not isinstance(self.backup_agent_uid, Unset):
            backup_agent_uid = str(self.backup_agent_uid)

        organization_uid: str | Unset = UNSET
        if not isinstance(self.organization_uid, Unset):
            organization_uid = str(self.organization_uid)

        name = self.name

        config_uid: str | Unset = UNSET
        if not isinstance(self.config_uid, Unset):
            config_uid = str(self.config_uid)

        backup_policy_uid: str | Unset = UNSET
        if not isinstance(self.backup_policy_uid, Unset):
            backup_policy_uid = str(self.backup_policy_uid)

        backup_policy_failure_message = self.backup_policy_failure_message

        operation_mode: str | Unset = UNSET
        if not isinstance(self.operation_mode, Unset):
            operation_mode = self.operation_mode.value

        destination = self.destination

        restore_points = self.restore_points

        last_run: str | Unset = UNSET
        if not isinstance(self.last_run, Unset):
            last_run = self.last_run.isoformat()

        last_end_time: str | Unset = UNSET
        if not isinstance(self.last_end_time, Unset):
            last_end_time = self.last_end_time.isoformat()

        last_duration = self.last_duration

        next_run: str | Unset = UNSET
        if not isinstance(self.next_run, Unset):
            next_run = self.next_run.isoformat()

        avg_duration = self.avg_duration

        backup_mode: str | Unset = UNSET
        if not isinstance(self.backup_mode, Unset):
            backup_mode = self.backup_mode.value

        target_type: str | Unset = UNSET
        if not isinstance(self.target_type, Unset):
            target_type = self.target_type.value

        is_enabled = self.is_enabled

        schedule_type: str | Unset = UNSET
        if not isinstance(self.schedule_type, Unset):
            schedule_type = self.schedule_type.value

        schedule_events: list[str] | Unset = UNSET
        if not isinstance(self.schedule_events, Unset):
            schedule_events = []
            for schedule_events_item_data in self.schedule_events:
                schedule_events_item = schedule_events_item_data.value
                schedule_events.append(schedule_events_item)

        last_modified_date: str | Unset = UNSET
        if not isinstance(self.last_modified_date, Unset):
            last_modified_date = self.last_modified_date.isoformat()

        last_modified_by = self.last_modified_by

        failure_message = self.failure_message

        backed_up_size = self.backed_up_size

        free_space = self.free_space

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if instance_uid is not UNSET:
            field_dict["instanceUid"] = instance_uid
        if backup_agent_uid is not UNSET:
            field_dict["backupAgentUid"] = backup_agent_uid
        if organization_uid is not UNSET:
            field_dict["organizationUid"] = organization_uid
        if name is not UNSET:
            field_dict["name"] = name
        if config_uid is not UNSET:
            field_dict["configUid"] = config_uid
        if backup_policy_uid is not UNSET:
            field_dict["backupPolicyUid"] = backup_policy_uid
        if backup_policy_failure_message is not UNSET:
            field_dict["backupPolicyFailureMessage"] = backup_policy_failure_message
        if operation_mode is not UNSET:
            field_dict["operationMode"] = operation_mode
        if destination is not UNSET:
            field_dict["destination"] = destination
        if restore_points is not UNSET:
            field_dict["restorePoints"] = restore_points
        if last_run is not UNSET:
            field_dict["lastRun"] = last_run
        if last_end_time is not UNSET:
            field_dict["lastEndTime"] = last_end_time
        if last_duration is not UNSET:
            field_dict["lastDuration"] = last_duration
        if next_run is not UNSET:
            field_dict["nextRun"] = next_run
        if avg_duration is not UNSET:
            field_dict["avgDuration"] = avg_duration
        if backup_mode is not UNSET:
            field_dict["backupMode"] = backup_mode
        if target_type is not UNSET:
            field_dict["targetType"] = target_type
        if is_enabled is not UNSET:
            field_dict["isEnabled"] = is_enabled
        if schedule_type is not UNSET:
            field_dict["scheduleType"] = schedule_type
        if schedule_events is not UNSET:
            field_dict["scheduleEvents"] = schedule_events
        if last_modified_date is not UNSET:
            field_dict["lastModifiedDate"] = last_modified_date
        if last_modified_by is not UNSET:
            field_dict["lastModifiedBy"] = last_modified_by
        if failure_message is not UNSET:
            field_dict["failureMessage"] = failure_message
        if backed_up_size is not UNSET:
            field_dict["backedUpSize"] = backed_up_size
        if free_space is not UNSET:
            field_dict["freeSpace"] = free_space

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        status = WindowsBackupAgentJobStatus(d.pop("status"))

        _instance_uid = d.pop("instanceUid", UNSET)
        instance_uid: UUID | Unset
        if isinstance(_instance_uid, Unset):
            instance_uid = UNSET
        else:
            instance_uid = UUID(_instance_uid)

        _backup_agent_uid = d.pop("backupAgentUid", UNSET)
        backup_agent_uid: UUID | Unset
        if isinstance(_backup_agent_uid, Unset):
            backup_agent_uid = UNSET
        else:
            backup_agent_uid = UUID(_backup_agent_uid)

        _organization_uid = d.pop("organizationUid", UNSET)
        organization_uid: UUID | Unset
        if isinstance(_organization_uid, Unset):
            organization_uid = UNSET
        else:
            organization_uid = UUID(_organization_uid)

        name = d.pop("name", UNSET)

        _config_uid = d.pop("configUid", UNSET)
        config_uid: UUID | Unset
        if isinstance(_config_uid, Unset):
            config_uid = UNSET
        else:
            config_uid = UUID(_config_uid)

        _backup_policy_uid = d.pop("backupPolicyUid", UNSET)
        backup_policy_uid: UUID | Unset
        if isinstance(_backup_policy_uid, Unset):
            backup_policy_uid = UNSET
        else:
            backup_policy_uid = UUID(_backup_policy_uid)

        backup_policy_failure_message = d.pop("backupPolicyFailureMessage", UNSET)

        _operation_mode = d.pop("operationMode", UNSET)
        operation_mode: WindowsBackupAgentJobOperationMode | Unset
        if isinstance(_operation_mode, Unset):
            operation_mode = UNSET
        else:
            operation_mode = WindowsBackupAgentJobOperationMode(_operation_mode)

        destination = d.pop("destination", UNSET)

        restore_points = d.pop("restorePoints", UNSET)

        _last_run = d.pop("lastRun", UNSET)
        last_run: datetime.datetime | Unset
        if isinstance(_last_run, Unset):
            last_run = UNSET
        else:
            last_run = datetime.datetime.fromisoformat(_last_run)

        _last_end_time = d.pop("lastEndTime", UNSET)
        last_end_time: datetime.datetime | Unset
        if isinstance(_last_end_time, Unset):
            last_end_time = UNSET
        else:
            last_end_time = datetime.datetime.fromisoformat(_last_end_time)

        last_duration = d.pop("lastDuration", UNSET)

        _next_run = d.pop("nextRun", UNSET)
        next_run: datetime.datetime | Unset
        if isinstance(_next_run, Unset):
            next_run = UNSET
        else:
            next_run = datetime.datetime.fromisoformat(_next_run)

        avg_duration = d.pop("avgDuration", UNSET)

        _backup_mode = d.pop("backupMode", UNSET)
        backup_mode: WindowsBackupAgentJobBackupMode | Unset
        if isinstance(_backup_mode, Unset):
            backup_mode = UNSET
        else:
            backup_mode = WindowsBackupAgentJobBackupMode(_backup_mode)

        _target_type = d.pop("targetType", UNSET)
        target_type: WindowsBackupAgentJobTargetType | Unset
        if isinstance(_target_type, Unset):
            target_type = UNSET
        else:
            target_type = WindowsBackupAgentJobTargetType(_target_type)

        is_enabled = d.pop("isEnabled", UNSET)

        _schedule_type = d.pop("scheduleType", UNSET)
        schedule_type: WindowsBackupAgentJobScheduleType | Unset
        if isinstance(_schedule_type, Unset):
            schedule_type = UNSET
        else:
            schedule_type = WindowsBackupAgentJobScheduleType(_schedule_type)

        _schedule_events = d.pop("scheduleEvents", UNSET)
        schedule_events: list[WindowsBackupAgentJobScheduleEventsItem] | Unset = UNSET
        if _schedule_events is not UNSET:
            schedule_events = []
            for schedule_events_item_data in _schedule_events:
                schedule_events_item = WindowsBackupAgentJobScheduleEventsItem(
                    schedule_events_item_data
                )

                schedule_events.append(schedule_events_item)

        _last_modified_date = d.pop("lastModifiedDate", UNSET)
        last_modified_date: datetime.datetime | Unset
        if isinstance(_last_modified_date, Unset):
            last_modified_date = UNSET
        else:
            last_modified_date = datetime.datetime.fromisoformat(_last_modified_date)

        last_modified_by = d.pop("lastModifiedBy", UNSET)

        failure_message = d.pop("failureMessage", UNSET)

        backed_up_size = d.pop("backedUpSize", UNSET)

        free_space = d.pop("freeSpace", UNSET)

        windows_backup_agent_job = cls(
            status=status,
            instance_uid=instance_uid,
            backup_agent_uid=backup_agent_uid,
            organization_uid=organization_uid,
            name=name,
            config_uid=config_uid,
            backup_policy_uid=backup_policy_uid,
            backup_policy_failure_message=backup_policy_failure_message,
            operation_mode=operation_mode,
            destination=destination,
            restore_points=restore_points,
            last_run=last_run,
            last_end_time=last_end_time,
            last_duration=last_duration,
            next_run=next_run,
            avg_duration=avg_duration,
            backup_mode=backup_mode,
            target_type=target_type,
            is_enabled=is_enabled,
            schedule_type=schedule_type,
            schedule_events=schedule_events,
            last_modified_date=last_modified_date,
            last_modified_by=last_modified_by,
            failure_message=failure_message,
            backed_up_size=backed_up_size,
            free_space=free_space,
        )

        windows_backup_agent_job.additional_properties = d
        return windows_backup_agent_job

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
