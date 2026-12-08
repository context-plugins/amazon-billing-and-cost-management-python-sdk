from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .savings_plans_pricing import SavingsPlansPricing, SavingsPlansPricingDict


class SavingsPlansCostCalculation(SdkBaseModel):
    pricing: Optional[SavingsPlansPricing] = UNSET


class SavingsPlansCostCalculationDict(TypedDict):
    pricing: NotRequired[SavingsPlansPricingDict]
