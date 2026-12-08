from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IndiaAdditionalInfo(SdkBaseModel):
    pan: Optional[str] = UNSET
    """India pan information associated with the account."""


class IndiaAdditionalInfoDict(TypedDict):
    pan: NotRequired[str]
