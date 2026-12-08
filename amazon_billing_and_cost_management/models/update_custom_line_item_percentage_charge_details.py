from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateCustomLineItemPercentageChargeDetails(SdkBaseModel):
    percentage_value: float = Field(alias="PercentageValue")
    """The custom line item's new percentage value. This will be multiplied against the combined value of its associated
    resources to determine its charge value."""


class UpdateCustomLineItemPercentageChargeDetailsDict(TypedDict):
    percentage_value: float
