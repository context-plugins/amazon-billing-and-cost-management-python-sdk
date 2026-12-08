from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListCostCategoryDefinitionsRequest(SdkBaseModel):
    effective_on: Optional[str] = Field(default=UNSET, alias="EffectiveOn")
    """The date when the cost category was effective."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The number of entries a paginated response contains."""

    supported_resource_types: Optional[list[str]] = Field(default=UNSET, alias="SupportedResourceTypes")
    """Filter cost category definitions that are supported by given resource types based on the latest version. If the
    filter is present, the result only includes Cost Categories that supports input resource type. If the filter isn't
    provided, no filtering is applied. The valid values are billing:rispgroupsharing, billing:billingview, and
    billing:creditsharing."""


class ListCostCategoryDefinitionsRequestDict(TypedDict):
    effective_on: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    supported_resource_types: NotRequired[list[str]]
