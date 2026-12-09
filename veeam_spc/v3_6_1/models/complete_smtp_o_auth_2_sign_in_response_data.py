from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.o_auth_2_credential import OAuth2Credential


T = TypeVar("T", bound="CompleteSmtpOAuth2SignInResponseData")


@_attrs_define
class CompleteSmtpOAuth2SignInResponseData:
    """
    Attributes:
        credential (None | OAuth2Credential | Unset): OAuth 2.0 pair of tokens.
    """

    credential: None | OAuth2Credential | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.o_auth_2_credential import OAuth2Credential

        credential: dict[str, Any] | None | Unset
        if isinstance(self.credential, Unset):
            credential = UNSET
        elif isinstance(self.credential, OAuth2Credential):
            credential = self.credential.to_dict()
        else:
            credential = self.credential

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if credential is not UNSET:
            field_dict["credential"] = credential

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.o_auth_2_credential import OAuth2Credential

        d = dict(src_dict)

        def _parse_credential(data: object) -> None | OAuth2Credential | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                credential_type_0 = OAuth2Credential.from_dict(data)

                return credential_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OAuth2Credential | Unset, data)

        credential = _parse_credential(d.pop("credential", UNSET))

        complete_smtp_o_auth_2_sign_in_response_data = cls(
            credential=credential,
        )

        complete_smtp_o_auth_2_sign_in_response_data.additional_properties = d
        return complete_smtp_o_auth_2_sign_in_response_data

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
