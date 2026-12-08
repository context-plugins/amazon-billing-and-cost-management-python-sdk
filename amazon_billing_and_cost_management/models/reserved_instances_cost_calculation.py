from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reserved_instances_pricing import ReservedInstancesPricing, ReservedInstancesPricingDict


class ReservedInstancesCostCalculation(SdkBaseModel):
    pricing: Optional[ReservedInstancesPricing] = UNSET


class ReservedInstancesCostCalculationDict(TypedDict):
    pricing: NotRequired[ReservedInstancesPricingDict]
