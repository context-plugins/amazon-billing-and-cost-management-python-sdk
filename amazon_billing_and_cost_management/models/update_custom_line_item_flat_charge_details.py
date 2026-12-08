from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateCustomLineItemFlatChargeDetails(SdkBaseModel):
    charge_value: float = Field(alias="ChargeValue")
    """The custom line item's new fixed charge value in USD."""


class UpdateCustomLineItemFlatChargeDetailsDict(TypedDict):
    charge_value: float
