from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_allocation_tag import CostAllocationTag, CostAllocationTagDict


class ListCostAllocationTagsResponse(SdkBaseModel):
    cost_allocation_tags: Optional[list[CostAllocationTag]] = Field(default=UNSET, alias="CostAllocationTags")
    """A list of cost allocation tags that includes the detailed metadata for each one."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""


class ListCostAllocationTagsResponseDict(TypedDict):
    cost_allocation_tags: NotRequired[list[CostAllocationTagDict]]
    next_token: NotRequired[str]
