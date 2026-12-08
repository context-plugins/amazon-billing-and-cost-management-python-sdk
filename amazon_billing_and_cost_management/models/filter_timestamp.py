from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FilterTimestamp(SdkBaseModel):
    after_timestamp: Optional[str] = Field(default=UNSET, alias="afterTimestamp")
    """Include results after this timestamp."""

    before_timestamp: Optional[str] = Field(default=UNSET, alias="beforeTimestamp")
    """Include results before this timestamp."""


class FilterTimestampDict(TypedDict):
    after_timestamp: NotRequired[str]
    before_timestamp: NotRequired[str]
