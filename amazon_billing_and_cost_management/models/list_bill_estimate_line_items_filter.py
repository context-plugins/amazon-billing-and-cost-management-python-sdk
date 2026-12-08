from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.match_option_startswith import MatchOptionStartswithOrStr
from .enums.name_list_bill_estimate_line_items_filter import NameListBillEstimateLineItemsFilterOrStr


class ListBillEstimateLineItemsFilter(SdkBaseModel):
    name: NameListBillEstimateLineItemsFilterOrStr
    """The name of the filter attribute."""

    values: list[str]
    """The values to filter by."""

    match_option: Optional[MatchOptionStartswithOrStr] = Field(default=UNSET, alias="matchOption")
    """The match option for the filter (e.g., equals, contains)."""


class ListBillEstimateLineItemsFilterDict(TypedDict):
    name: NameListBillEstimateLineItemsFilterOrStr
    values: list[str]
    match_option: NotRequired[MatchOptionStartswithOrStr]
