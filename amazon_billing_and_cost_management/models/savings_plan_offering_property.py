from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_savings_plan_offering_property import NameSavingsPlanOfferingPropertyOrStr


class SavingsPlanOfferingProperty(SdkBaseModel):
    name: Optional[NameSavingsPlanOfferingPropertyOrStr] = UNSET
    """The property name."""

    value: Optional[str] = UNSET
    """The property value."""


class SavingsPlanOfferingPropertyDict(TypedDict):
    name: NotRequired[NameSavingsPlanOfferingPropertyOrStr]
    value: NotRequired[str]
