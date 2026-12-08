from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_credit import TypeCreditOrStr
from .line_item_filter import LineItemFilter, LineItemFilterDict
from .list_custom_line_item_flat_charge_details import (
    ListCustomLineItemFlatChargeDetails,
    ListCustomLineItemFlatChargeDetailsDict,
)
from .list_custom_line_item_percentage_charge_details import (
    ListCustomLineItemPercentageChargeDetails,
    ListCustomLineItemPercentageChargeDetailsDict,
)


class ListCustomLineItemChargeDetails(SdkBaseModel):
    flat: Optional[ListCustomLineItemFlatChargeDetails] = Field(default=UNSET, alias="Flat")
    percentage: Optional[ListCustomLineItemPercentageChargeDetails] = Field(default=UNSET, alias="Percentage")
    type_: TypeCreditOrStr = Field(alias="Type")
    """The type of the custom line item that indicates whether the charge is a fee or credit."""

    line_item_filters: Optional[list[LineItemFilter]] = Field(default=UNSET, alias="LineItemFilters")
    """A representation of the line item filter."""


class ListCustomLineItemChargeDetailsDict(TypedDict):
    flat: NotRequired[ListCustomLineItemFlatChargeDetailsDict]
    percentage: NotRequired[ListCustomLineItemPercentageChargeDetailsDict]
    type_: TypeCreditOrStr
    line_item_filters: NotRequired[list[LineItemFilterDict]]
