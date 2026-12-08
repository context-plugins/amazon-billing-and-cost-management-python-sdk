from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_pricing import ResourcePricing, ResourcePricingDict
from .usage import Usage, UsageDict


class ResourceCostCalculation(SdkBaseModel):
    usages: Optional[list[Usage]] = UNSET
    """Usage details of the resource recommendation."""

    pricing: Optional[ResourcePricing] = UNSET


class ResourceCostCalculationDict(TypedDict):
    usages: NotRequired[list[UsageDict]]
    pricing: NotRequired[ResourcePricingDict]
