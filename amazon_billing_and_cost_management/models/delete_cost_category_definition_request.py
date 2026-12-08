from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteCostCategoryDefinitionRequest(SdkBaseModel):
    cost_category_arn: str = Field(alias="CostCategoryArn")
    """The unique identifier for your cost category."""


class DeleteCostCategoryDefinitionRequestDict(TypedDict):
    cost_category_arn: str
