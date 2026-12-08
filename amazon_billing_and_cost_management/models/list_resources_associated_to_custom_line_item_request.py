from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_resources_associated_to_custom_line_item_filter import (
    ListResourcesAssociatedToCustomLineItemFilter,
    ListResourcesAssociatedToCustomLineItemFilterDict,
)


class ListResourcesAssociatedToCustomLineItemRequest(SdkBaseModel):
    billing_period: Optional[str] = Field(default=UNSET, alias="BillingPeriod")
    """The billing period for which the resource associations will be listed."""

    arn: str = Field(alias="Arn")
    """The ARN of the custom line item for which the resource associations will be listed."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """(Optional) The maximum number of resource associations to be retrieved."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """(Optional) The pagination token that's returned by a previous request."""

    filters: Optional[ListResourcesAssociatedToCustomLineItemFilter] = Field(default=UNSET, alias="Filters")


class ListResourcesAssociatedToCustomLineItemRequestDict(TypedDict):
    billing_period: NotRequired[str]
    arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[ListResourcesAssociatedToCustomLineItemFilterDict]
