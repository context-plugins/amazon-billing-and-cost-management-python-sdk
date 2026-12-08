from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteCostCategoryDefinitionResponse(SdkBaseModel):
    cost_category_arn: Optional[str] = Field(default=UNSET, alias="CostCategoryArn")
    """The unique identifier for your cost category."""

    effective_end: Optional[str] = Field(default=UNSET, alias="EffectiveEnd")
    """The effective end date of the cost category as a result of deleting it. No costs after this date is categorized
    by the deleted cost category."""


class DeleteCostCategoryDefinitionResponseDict(TypedDict):
    cost_category_arn: NotRequired[str]
    effective_end: NotRequired[str]
