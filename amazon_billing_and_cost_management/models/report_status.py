from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.last_status import LastStatusOrStr


class ReportStatus(SdkBaseModel):
    last_delivery: Optional[str] = Field(default=UNSET, alias="lastDelivery")
    """A timestamp that gives the date of a report delivery."""

    last_status: Optional[LastStatusOrStr] = Field(default=UNSET, alias="lastStatus")
    """An enum that gives the status of a report delivery."""


class ReportStatusDict(TypedDict):
    last_delivery: NotRequired[str]
    last_status: NotRequired[LastStatusOrStr]
