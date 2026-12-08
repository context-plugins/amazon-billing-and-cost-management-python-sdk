from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_category_reference import CostCategoryReference, CostCategoryReferenceDict


class ListCostCategoryDefinitionsResponse(SdkBaseModel):
    cost_category_references: Optional[list[CostCategoryReference]] = Field(
        default=UNSET, alias="CostCategoryReferences"
    )
    """A reference to a cost category that contains enough information to identify the Cost Category."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""


class ListCostCategoryDefinitionsResponseDict(TypedDict):
    cost_category_references: NotRequired[list[CostCategoryReferenceDict]]
    next_token: NotRequired[str]
