from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCostCategoryDefinitionResponse(SdkBaseModel):
    cost_category_arn: Optional[str] = Field(default=UNSET, alias="CostCategoryArn")
    """The unique identifier for your newly created cost category."""

    effective_start: Optional[str] = Field(default=UNSET, alias="EffectiveStart")
    """The cost category's effective start date. It can only be a billing start date (first day of the month)."""


class CreateCostCategoryDefinitionResponseDict(TypedDict):
    cost_category_arn: NotRequired[str]
    effective_start: NotRequired[str]
