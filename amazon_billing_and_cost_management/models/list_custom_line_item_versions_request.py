from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_custom_line_item_versions_filter import (
    ListCustomLineItemVersionsFilter,
    ListCustomLineItemVersionsFilterDict,
)


class ListCustomLineItemVersionsRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) for the custom line item."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of custom line item versions to retrieve."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent calls to retrieve custom line item versions."""

    filters: Optional[ListCustomLineItemVersionsFilter] = Field(default=UNSET, alias="Filters")


class ListCustomLineItemVersionsRequestDict(TypedDict):
    arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[ListCustomLineItemVersionsFilterDict]
