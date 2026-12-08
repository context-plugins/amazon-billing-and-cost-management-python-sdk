from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_list_cost_allocation_tags_request import StatusListCostAllocationTagsRequestOrStr
from .enums.type_list_cost_allocation_tags_request import TypeListCostAllocationTagsRequestOrStr


class ListCostAllocationTagsRequest(SdkBaseModel):
    status: Optional[StatusListCostAllocationTagsRequestOrStr] = Field(default=UNSET, alias="Status")
    """The status of cost allocation tag keys that are returned for this request."""

    tag_keys: Optional[list[str]] = Field(default=UNSET, alias="TagKeys")
    """The list of cost allocation tag keys that are returned for this request."""

    type_: Optional[TypeListCostAllocationTagsRequestOrStr] = Field(default=UNSET, alias="Type")
    """The type of CostAllocationTag object that are returned for this request. The AWSGenerated type tags are tags that
    Amazon Web Services defines and applies to support Amazon Web Services resources for cost allocation purposes. The
    UserDefined type tags are tags that you define, create, and apply to resources."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of objects that are returned for this request. By default, the request returns 100 results."""


class ListCostAllocationTagsRequestDict(TypedDict):
    status: NotRequired[StatusListCostAllocationTagsRequestOrStr]
    tag_keys: NotRequired[list[str]]
    type_: NotRequired[TypeListCostAllocationTagsRequestOrStr]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
