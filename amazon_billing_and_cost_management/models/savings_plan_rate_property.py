from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_savings_plan_rate_property import NameSavingsPlanRatePropertyOrStr


class SavingsPlanRateProperty(SdkBaseModel):
    name: Optional[NameSavingsPlanRatePropertyOrStr] = UNSET
    """The property name."""

    value: Optional[str] = UNSET
    """The property value."""


class SavingsPlanRatePropertyDict(TypedDict):
    name: NotRequired[NameSavingsPlanRatePropertyOrStr]
    value: NotRequired[str]
