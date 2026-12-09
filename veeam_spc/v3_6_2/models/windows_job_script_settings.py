from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.windows_job_script_settings_mode import WindowsJobScriptSettingsMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.windows_job_script import WindowsJobScript
    from ..models.windows_job_script_execution_account import (
        WindowsJobScriptExecutionAccount,
    )


T = TypeVar("T", bound="WindowsJobScriptSettings")


@_attrs_define
class WindowsJobScriptSettings:
    """
    Attributes:
        mode (WindowsJobScriptSettingsMode | Unset): Script processing mode. Default:
            WindowsJobScriptSettingsMode.DISABLED.
        pre_freeze_script (None | Unset | WindowsJobScript): Path to a pre-freeze script file.
        post_thaw_script (None | Unset | WindowsJobScript): Path to a post-thaw script file.
        credentials (None | Unset | WindowsJobScriptExecutionAccount): Credentials of a user account with permissions to
            run scripts.
    """

    mode: WindowsJobScriptSettingsMode | Unset = WindowsJobScriptSettingsMode.DISABLED
    pre_freeze_script: None | Unset | WindowsJobScript = UNSET
    post_thaw_script: None | Unset | WindowsJobScript = UNSET
    credentials: None | Unset | WindowsJobScriptExecutionAccount = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.windows_job_script import WindowsJobScript
        from ..models.windows_job_script_execution_account import (
            WindowsJobScriptExecutionAccount,
        )

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        pre_freeze_script: dict[str, Any] | None | Unset
        if isinstance(self.pre_freeze_script, Unset):
            pre_freeze_script = UNSET
        elif isinstance(self.pre_freeze_script, WindowsJobScript):
            pre_freeze_script = self.pre_freeze_script.to_dict()
        else:
            pre_freeze_script = self.pre_freeze_script

        post_thaw_script: dict[str, Any] | None | Unset
        if isinstance(self.post_thaw_script, Unset):
            post_thaw_script = UNSET
        elif isinstance(self.post_thaw_script, WindowsJobScript):
            post_thaw_script = self.post_thaw_script.to_dict()
        else:
            post_thaw_script = self.post_thaw_script

        credentials: dict[str, Any] | None | Unset
        if isinstance(self.credentials, Unset):
            credentials = UNSET
        elif isinstance(self.credentials, WindowsJobScriptExecutionAccount):
            credentials = self.credentials.to_dict()
        else:
            credentials = self.credentials

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mode is not UNSET:
            field_dict["mode"] = mode
        if pre_freeze_script is not UNSET:
            field_dict["preFreezeScript"] = pre_freeze_script
        if post_thaw_script is not UNSET:
            field_dict["postThawScript"] = post_thaw_script
        if credentials is not UNSET:
            field_dict["credentials"] = credentials

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.windows_job_script import WindowsJobScript
        from ..models.windows_job_script_execution_account import (
            WindowsJobScriptExecutionAccount,
        )

        d = dict(src_dict)
        _mode = d.pop("mode", UNSET)
        mode: WindowsJobScriptSettingsMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = WindowsJobScriptSettingsMode(_mode)

        def _parse_pre_freeze_script(data: object) -> None | Unset | WindowsJobScript:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pre_freeze_script_type_0 = WindowsJobScript.from_dict(data)

                return pre_freeze_script_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsJobScript, data)

        pre_freeze_script = _parse_pre_freeze_script(d.pop("preFreezeScript", UNSET))

        def _parse_post_thaw_script(data: object) -> None | Unset | WindowsJobScript:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                post_thaw_script_type_0 = WindowsJobScript.from_dict(data)

                return post_thaw_script_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsJobScript, data)

        post_thaw_script = _parse_post_thaw_script(d.pop("postThawScript", UNSET))

        def _parse_credentials(
            data: object,
        ) -> None | Unset | WindowsJobScriptExecutionAccount:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credentials_type_0 = WindowsJobScriptExecutionAccount.from_dict(data)

                return credentials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WindowsJobScriptExecutionAccount, data)

        credentials = _parse_credentials(d.pop("credentials", UNSET))

        windows_job_script_settings = cls(
            mode=mode,
            pre_freeze_script=pre_freeze_script,
            post_thaw_script=post_thaw_script,
            credentials=credentials,
        )

        windows_job_script_settings.additional_properties = d
        return windows_job_script_settings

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
