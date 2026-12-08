from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .estimated_discounts import EstimatedDiscounts, EstimatedDiscountsDict


class ResourcePricing(SdkBaseModel):
    estimated_cost_before_discounts: Optional[float] = Field(default=UNSET, alias="estimatedCostBeforeDiscounts")
    """The savings estimate using Amazon Web Services public pricing without incorporating any discounts."""

    estimated_net_unused_amortized_commitments: Optional[float] = Field(
        default=UNSET, alias="estimatedNetUnusedAmortizedCommitments"
    )
    """The estimated net unused amortized commitment for the recommendation."""

    estimated_discounts: Optional[EstimatedDiscounts] = Field(default=UNSET, alias="estimatedDiscounts")
    estimated_cost_after_discounts: Optional[float] = Field(default=UNSET, alias="estimatedCostAfterDiscounts")
    """The savings estimate incorporating all discounts with Amazon Web Services, such as Reserved Instances and Savings
    Plans."""


class ResourcePricingDict(TypedDict):
    estimated_cost_before_discounts: NotRequired[float]
    estimated_net_unused_amortized_commitments: NotRequired[float]
    estimated_discounts: NotRequired[EstimatedDiscountsDict]
    estimated_cost_after_discounts: NotRequired[float]
