from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListCostCategoryResourceAssociationsRequest(SdkBaseModel):
    cost_category_arn: Optional[str] = Field(default=UNSET, alias="CostCategoryArn")
    """The unique identifier for your cost category."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The number of entries a paginated response contains."""


class ListCostCategoryResourceAssociationsRequestDict(TypedDict):
    cost_category_arn: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
