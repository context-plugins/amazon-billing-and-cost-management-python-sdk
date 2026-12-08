from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.value import ValueOrStr


class BillingPreferenceForKey(SdkBaseModel):
    key: str
    """The preference key. Format depends on the feature being updated."""

    value: ValueOrStr
    """The preference value. Valid values: ENABLED or DISABLED."""


class BillingPreferenceForKeyDict(TypedDict):
    key: str
    value: ValueOrStr
