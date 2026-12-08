from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BillingResourceTag(SdkBaseModel):
    key: str
    """The key that's associated with the tag."""

    value: Optional[str] = UNSET
    """The value that's associated with the tag."""


class BillingResourceTagDict(TypedDict):
    key: str
    value: NotRequired[str]
