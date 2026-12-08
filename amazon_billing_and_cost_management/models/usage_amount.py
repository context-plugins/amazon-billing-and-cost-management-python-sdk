from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UsageAmount(SdkBaseModel):
    start_hour: str = Field(alias="startHour")
    """The start hour of the usage period."""

    amount: float
    """The usage amount for the period."""


class UsageAmountDict(TypedDict):
    start_hour: str
    amount: float
