from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Authority(SdkBaseModel):
    country: str
    """The country code for the country that the address is in."""

    state: Optional[str] = UNSET
    """The state that the address is located."""


class AuthorityDict(TypedDict):
    country: str
    state: NotRequired[str]
