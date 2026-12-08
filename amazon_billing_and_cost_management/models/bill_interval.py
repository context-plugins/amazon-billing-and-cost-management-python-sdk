from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BillInterval(SdkBaseModel):
    start: Optional[str] = UNSET
    """The start date and time of the interval."""

    end: Optional[str] = UNSET
    """The end date and time of the interval."""


class BillIntervalDict(TypedDict):
    start: NotRequired[str]
    end: NotRequired[str]
