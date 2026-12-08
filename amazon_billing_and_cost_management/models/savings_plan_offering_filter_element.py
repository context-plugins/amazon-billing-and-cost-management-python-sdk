from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_savings_plan_offering_filter_element import NameSavingsPlanOfferingFilterElementOrStr


class SavingsPlanOfferingFilterElement(SdkBaseModel):
    name: Optional[NameSavingsPlanOfferingFilterElementOrStr] = UNSET
    """The filter name."""

    values: Optional[list[str]] = UNSET
    """The filter values."""


class SavingsPlanOfferingFilterElementDict(TypedDict):
    name: NotRequired[NameSavingsPlanOfferingFilterElementOrStr]
    values: NotRequired[list[str]]
