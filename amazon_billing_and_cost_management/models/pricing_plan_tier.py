from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PricingPlanTier(SdkBaseModel):
    tier_minimum: str = Field(alias="tierMinimum")
    """The minimum spend threshold for this tier."""

    tier_maximum: Optional[str] = Field(default=UNSET, alias="tierMaximum")
    """The maximum spend threshold for this tier."""

    base_charge: str = Field(alias="baseCharge")
    """The base charge for this tier."""

    additional_percentage_of_aggregate_charges: str = Field(alias="additionalPercentageOfAggregateCharges")
    """The additional percentage applied to aggregate charges in this tier."""

    aggregate_charges_adjustment: str = Field(alias="aggregateChargesAdjustment")
    """The adjustment applied to aggregate charges."""

    incremental: bool
    """Whether the tier charges are calculated incrementally."""

    increment: Optional[str] = UNSET
    """The increment amount for incremental tier calculations."""

    increment_charge: Optional[str] = Field(default=UNSET, alias="incrementCharge")
    """The charge per increment."""


class PricingPlanTierDict(TypedDict):
    tier_minimum: str
    tier_maximum: NotRequired[str]
    base_charge: str
    additional_percentage_of_aggregate_charges: str
    aggregate_charges_adjustment: str
    incremental: bool
    increment: NotRequired[str]
    increment_charge: NotRequired[str]
