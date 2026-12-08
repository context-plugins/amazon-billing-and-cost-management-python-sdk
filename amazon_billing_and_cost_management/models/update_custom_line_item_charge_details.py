from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .line_item_filter import LineItemFilter, LineItemFilterDict
from .update_custom_line_item_flat_charge_details import (
    UpdateCustomLineItemFlatChargeDetails,
    UpdateCustomLineItemFlatChargeDetailsDict,
)
from .update_custom_line_item_percentage_charge_details import (
    UpdateCustomLineItemPercentageChargeDetails,
    UpdateCustomLineItemPercentageChargeDetailsDict,
)


class UpdateCustomLineItemChargeDetails(SdkBaseModel):
    flat: Optional[UpdateCustomLineItemFlatChargeDetails] = Field(default=UNSET, alias="Flat")
    percentage: Optional[UpdateCustomLineItemPercentageChargeDetails] = Field(default=UNSET, alias="Percentage")
    line_item_filters: Optional[list[LineItemFilter]] = Field(default=UNSET, alias="LineItemFilters")
    """A representation of the line item filter."""


class UpdateCustomLineItemChargeDetailsDict(TypedDict):
    flat: NotRequired[UpdateCustomLineItemFlatChargeDetailsDict]
    percentage: NotRequired[UpdateCustomLineItemPercentageChargeDetailsDict]
    line_item_filters: NotRequired[list[LineItemFilterDict]]
