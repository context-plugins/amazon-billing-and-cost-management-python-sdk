from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListCustomLineItemPercentageChargeDetails(SdkBaseModel):
    percentage_value: float = Field(alias="PercentageValue")
    """The custom line item's percentage value. This will be multiplied against the combined value of its associated
    resources to determine its charge value."""


class ListCustomLineItemPercentageChargeDetailsDict(TypedDict):
    percentage_value: float
