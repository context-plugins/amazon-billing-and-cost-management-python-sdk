from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomLineItemPercentageChargeDetails(SdkBaseModel):
    percentage_value: float = Field(alias="PercentageValue")
    """The custom line item's percentage value. This will be multiplied against the combined value of its associated
    resources to determine its charge value."""

    associated_values: Optional[list[str]] = Field(default=UNSET, alias="AssociatedValues")
    """A list of resource ARNs to associate to the percentage custom line item."""


class CustomLineItemPercentageChargeDetailsDict(TypedDict):
    percentage_value: float
    associated_values: NotRequired[list[str]]
