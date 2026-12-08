from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_line_item_flat_charge_details import CustomLineItemFlatChargeDetails, CustomLineItemFlatChargeDetailsDict
from .custom_line_item_percentage_charge_details import (
    CustomLineItemPercentageChargeDetails,
    CustomLineItemPercentageChargeDetailsDict,
)
from .enums.type_credit import TypeCreditOrStr
from .line_item_filter import LineItemFilter, LineItemFilterDict


class CustomLineItemChargeDetails(SdkBaseModel):
    flat: Optional[CustomLineItemFlatChargeDetails] = Field(default=UNSET, alias="Flat")
    percentage: Optional[CustomLineItemPercentageChargeDetails] = Field(default=UNSET, alias="Percentage")
    type_: TypeCreditOrStr = Field(alias="Type")
    """The type of the custom line item that indicates whether the charge is a fee or credit."""

    line_item_filters: Optional[list[LineItemFilter]] = Field(default=UNSET, alias="LineItemFilters")
    """A representation of the line item filter."""


class CustomLineItemChargeDetailsDict(TypedDict):
    flat: NotRequired[CustomLineItemFlatChargeDetailsDict]
    percentage: NotRequired[CustomLineItemPercentageChargeDetailsDict]
    type_: TypeCreditOrStr
    line_item_filters: NotRequired[list[LineItemFilterDict]]
