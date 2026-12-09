from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.linux_job_script import LinuxJobScript


T = TypeVar("T", bound="LinuxJobScriptSettings")


@_attrs_define
class LinuxJobScriptSettings:
    """
    Attributes:
        enabled (bool | Unset): Indicates whether script processing is enabled. Default: False.
        pre_job_script (LinuxJobScript | None | Unset): Path to a pre-job script.
        post_job_script (LinuxJobScript | None | Unset): Path to a post-job script.
        pre_freeze_script (LinuxJobScript | None | Unset): Path to a pre-freeze script.
        post_thaw_script (LinuxJobScript | None | Unset): Path to a post-thaw script.
    """

    enabled: bool | Unset = False
    pre_job_script: LinuxJobScript | None | Unset = UNSET
    post_job_script: LinuxJobScript | None | Unset = UNSET
    pre_freeze_script: LinuxJobScript | None | Unset = UNSET
    post_thaw_script: LinuxJobScript | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.linux_job_script import LinuxJobScript

        enabled = self.enabled

        pre_job_script: dict[str, Any] | None | Unset
        if isinstance(self.pre_job_script, Unset):
            pre_job_script = UNSET
        elif isinstance(self.pre_job_script, LinuxJobScript):
            pre_job_script = self.pre_job_script.to_dict()
        else:
            pre_job_script = self.pre_job_script

        post_job_script: dict[str, Any] | None | Unset
        if isinstance(self.post_job_script, Unset):
            post_job_script = UNSET
        elif isinstance(self.post_job_script, LinuxJobScript):
            post_job_script = self.post_job_script.to_dict()
        else:
            post_job_script = self.post_job_script

        pre_freeze_script: dict[str, Any] | None | Unset
        if isinstance(self.pre_freeze_script, Unset):
            pre_freeze_script = UNSET
        elif isinstance(self.pre_freeze_script, LinuxJobScript):
            pre_freeze_script = self.pre_freeze_script.to_dict()
        else:
            pre_freeze_script = self.pre_freeze_script

        post_thaw_script: dict[str, Any] | None | Unset
        if isinstance(self.post_thaw_script, Unset):
            post_thaw_script = UNSET
        elif isinstance(self.post_thaw_script, LinuxJobScript):
            post_thaw_script = self.post_thaw_script.to_dict()
        else:
            post_thaw_script = self.post_thaw_script

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if pre_job_script is not UNSET:
            field_dict["preJobScript"] = pre_job_script
        if post_job_script is not UNSET:
            field_dict["postJobScript"] = post_job_script
        if pre_freeze_script is not UNSET:
            field_dict["preFreezeScript"] = pre_freeze_script
        if post_thaw_script is not UNSET:
            field_dict["postThawScript"] = post_thaw_script

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.linux_job_script import LinuxJobScript

        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        def _parse_pre_job_script(data: object) -> LinuxJobScript | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pre_job_script_type_0 = LinuxJobScript.from_dict(data)

                return pre_job_script_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxJobScript | None | Unset, data)

        pre_job_script = _parse_pre_job_script(d.pop("preJobScript", UNSET))

        def _parse_post_job_script(data: object) -> LinuxJobScript | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                post_job_script_type_0 = LinuxJobScript.from_dict(data)

                return post_job_script_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxJobScript | None | Unset, data)

        post_job_script = _parse_post_job_script(d.pop("postJobScript", UNSET))

        def _parse_pre_freeze_script(data: object) -> LinuxJobScript | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pre_freeze_script_type_0 = LinuxJobScript.from_dict(data)

                return pre_freeze_script_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxJobScript | None | Unset, data)

        pre_freeze_script = _parse_pre_freeze_script(d.pop("preFreezeScript", UNSET))

        def _parse_post_thaw_script(data: object) -> LinuxJobScript | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                post_thaw_script_type_0 = LinuxJobScript.from_dict(data)

                return post_thaw_script_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinuxJobScript | None | Unset, data)

        post_thaw_script = _parse_post_thaw_script(d.pop("postThawScript", UNSET))

        linux_job_script_settings = cls(
            enabled=enabled,
            pre_job_script=pre_job_script,
            post_job_script=post_job_script,
            pre_freeze_script=pre_freeze_script,
            post_thaw_script=post_thaw_script,
        )

        linux_job_script_settings.additional_properties = d
        return linux_job_script_settings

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
