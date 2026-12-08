from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_category import CostCategory, CostCategoryDict


class DescribeCostCategoryDefinitionResponse(SdkBaseModel):
    cost_category: Optional[CostCategory] = Field(default=UNSET, alias="CostCategory")


class DescribeCostCategoryDefinitionResponseDict(TypedDict):
    cost_category: NotRequired[CostCategoryDict]
