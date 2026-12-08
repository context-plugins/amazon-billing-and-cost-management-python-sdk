from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_savings_plan_rate_filter import NameSavingsPlanRateFilterOrStr


class SavingsPlanRateFilter(SdkBaseModel):
    name: Optional[NameSavingsPlanRateFilterOrStr] = UNSET
    """The filter name."""

    values: Optional[list[str]] = UNSET
    """The filter values."""


class SavingsPlanRateFilterDict(TypedDict):
    name: NotRequired[NameSavingsPlanRateFilterOrStr]
    values: NotRequired[list[str]]
