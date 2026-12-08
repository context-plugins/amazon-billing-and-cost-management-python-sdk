from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_savings_plan_offering_rate_filter_element import NameSavingsPlanOfferingRateFilterElementOrStr


class SavingsPlanOfferingRateFilterElement(SdkBaseModel):
    name: Optional[NameSavingsPlanOfferingRateFilterElementOrStr] = UNSET
    """The filter name."""

    values: Optional[list[str]] = UNSET
    """The filter values."""


class SavingsPlanOfferingRateFilterElementDict(TypedDict):
    name: NotRequired[NameSavingsPlanOfferingRateFilterElementOrStr]
    values: NotRequired[list[str]]
