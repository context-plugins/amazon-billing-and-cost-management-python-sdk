from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCostCategoriesResponse(SdkBaseModel):
    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """If the number of objects that are still available for retrieval exceeds the quota, Amazon Web Services returns a
    NextPageToken value in the response. To retrieve the next batch of objects, provide the marker from the prior call
    in your next request."""

    cost_category_names: Optional[list[str]] = Field(default=UNSET, alias="CostCategoryNames")
    """The names of the cost categories."""

    cost_category_values: Optional[list[str]] = Field(default=UNSET, alias="CostCategoryValues")
    """The cost category values. If the CostCategoryName key isn't specified in the request, the CostCategoryValues
    fields aren't returned."""

    return_size: int = Field(alias="ReturnSize")
    """The number of objects that are returned."""

    total_size: int = Field(alias="TotalSize")
    """The total number of objects."""


class GetCostCategoriesResponseDict(TypedDict):
    next_page_token: NotRequired[str]
    cost_category_names: NotRequired[list[str]]
    cost_category_values: NotRequired[list[str]]
    return_size: int
    total_size: int
