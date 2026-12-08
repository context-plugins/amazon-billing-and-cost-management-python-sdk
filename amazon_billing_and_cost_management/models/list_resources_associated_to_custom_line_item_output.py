from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_resources_associated_to_custom_line_item_response_element import (
    ListResourcesAssociatedToCustomLineItemResponseElement,
    ListResourcesAssociatedToCustomLineItemResponseElementDict,
)


class ListResourcesAssociatedToCustomLineItemOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The custom line item ARN for which the resource associations are listed."""

    associated_resources: Optional[list[ListResourcesAssociatedToCustomLineItemResponseElement]] = Field(
        default=UNSET, alias="AssociatedResources"
    )
    """A list of ListResourcesAssociatedToCustomLineItemResponseElement for each resource association retrieved."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to be used in subsequent requests to retrieve additional results."""


class ListResourcesAssociatedToCustomLineItemOutputDict(TypedDict):
    arn: NotRequired[str]
    associated_resources: NotRequired[list[ListResourcesAssociatedToCustomLineItemResponseElementDict]]
    next_token: NotRequired[str]
