from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_line_item_list_element import CustomLineItemListElement, CustomLineItemListElementDict


class ListCustomLineItemsOutput(SdkBaseModel):
    custom_line_items: Optional[list[CustomLineItemListElement]] = Field(default=UNSET, alias="CustomLineItems")
    """A list of FreeFormLineItemListElements received."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token that's used on subsequent calls to get custom line items (FFLIs)."""


class ListCustomLineItemsOutputDict(TypedDict):
    custom_line_items: NotRequired[list[CustomLineItemListElementDict]]
    next_token: NotRequired[str]
