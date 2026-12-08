from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeCostCategoryDefinitionRequest(SdkBaseModel):
    cost_category_arn: str = Field(alias="CostCategoryArn")
    """The unique identifier for your cost category."""

    effective_on: Optional[str] = Field(default=UNSET, alias="EffectiveOn")
    """The date when the cost category was effective."""


class DescribeCostCategoryDefinitionRequestDict(TypedDict):
    cost_category_arn: str
    effective_on: NotRequired[str]
