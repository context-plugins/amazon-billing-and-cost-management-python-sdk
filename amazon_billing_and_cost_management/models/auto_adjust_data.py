from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.auto_adjust_type import AutoAdjustTypeOrStr
from .historical_options import HistoricalOptions, HistoricalOptionsDict


class AutoAdjustData(SdkBaseModel):
    auto_adjust_type: AutoAdjustTypeOrStr = Field(alias="AutoAdjustType")
    """The string that defines whether your budget auto-adjusts based on historical or forecasted data."""

    historical_options: Optional[HistoricalOptions] = Field(default=UNSET, alias="HistoricalOptions")
    last_auto_adjust_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastAutoAdjustTime")
    """The last time that your budget was auto-adjusted."""


class AutoAdjustDataDict(TypedDict):
    auto_adjust_type: AutoAdjustTypeOrStr
    historical_options: NotRequired[HistoricalOptionsDict]
    last_auto_adjust_time: NotRequired[RFC3339DateTime]
