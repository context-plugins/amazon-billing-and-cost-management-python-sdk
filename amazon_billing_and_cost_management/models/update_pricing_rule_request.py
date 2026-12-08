from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_discount import TypeDiscountOrStr
from .update_tiering_input import UpdateTieringInput, UpdateTieringInputDict


class UpdatePricingRuleRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the pricing rule to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The new name of the pricing rule. The name must be unique to each pricing rule."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The new description for the pricing rule."""

    type_: Optional[TypeDiscountOrStr] = Field(default=UNSET, alias="Type")
    """The new pricing rule type."""

    modifier_percentage: Optional[float] = Field(default=UNSET, alias="ModifierPercentage")
    """The new modifier to show pricing plan rates as a percentage. Your entry will be rounded to the nearest 2 decimal
    places."""

    tiering: Optional[UpdateTieringInput] = Field(default=UNSET, alias="Tiering")


class UpdatePricingRuleRequestDict(TypedDict):
    arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    type_: NotRequired[TypeDiscountOrStr]
    modifier_percentage: NotRequired[float]
    tiering: NotRequired[UpdateTieringInputDict]
