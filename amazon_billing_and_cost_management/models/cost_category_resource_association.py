from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CostCategoryResourceAssociation(SdkBaseModel):
    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The unique identifier for an associated resource."""

    cost_category_name: Optional[str] = Field(default=UNSET, alias="CostCategoryName")
    cost_category_arn: Optional[str] = Field(default=UNSET, alias="CostCategoryArn")
    """The unique identifier for your cost category."""


class CostCategoryResourceAssociationDict(TypedDict):
    resource_arn: NotRequired[str]
    cost_category_name: NotRequired[str]
    cost_category_arn: NotRequired[str]
