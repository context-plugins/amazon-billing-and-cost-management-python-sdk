from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UsageQuantity(SdkBaseModel):
    start_hour: Optional[str] = Field(default=UNSET, alias="startHour")
    """The start hour of the usage period."""

    unit: Optional[str] = UNSET
    """The unit of measurement for the usage quantity."""

    amount: Optional[float] = UNSET
    """The numeric value of the usage quantity."""


class UsageQuantityDict(TypedDict):
    start_hour: NotRequired[str]
    unit: NotRequired[str]
    amount: NotRequired[float]
