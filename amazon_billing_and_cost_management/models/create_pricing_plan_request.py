from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePricingPlanRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the pricing plan. The names must be unique to each pricing plan."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the pricing plan."""

    pricing_rule_arns: Optional[list[str]] = Field(default=UNSET, alias="PricingRuleArns")
    """A list of Amazon Resource Names (ARNs) that define the pricing plan parameters."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """A map that contains tag keys and tag values that are attached to a pricing plan."""


class CreatePricingPlanRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    pricing_rule_arns: NotRequired[list[str]]
    tags: NotRequired[dict[str, str]]
