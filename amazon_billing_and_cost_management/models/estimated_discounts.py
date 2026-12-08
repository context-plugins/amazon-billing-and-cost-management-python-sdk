from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EstimatedDiscounts(SdkBaseModel):
    savings_plans_discount: Optional[float] = Field(default=UNSET, alias="savingsPlansDiscount")
    """Estimated Savings Plans discounts."""

    reserved_instances_discount: Optional[float] = Field(default=UNSET, alias="reservedInstancesDiscount")
    """Estimated reserved instance discounts."""

    other_discount: Optional[float] = Field(default=UNSET, alias="otherDiscount")
    """Estimated other discounts include all discounts that are not itemized. Itemized discounts include
    reservedInstanceDiscount and savingsPlansDiscount."""


class EstimatedDiscountsDict(TypedDict):
    savings_plans_discount: NotRequired[float]
    reserved_instances_discount: NotRequired[float]
    other_discount: NotRequired[float]
