from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BusinessSupportTierCharge(SdkBaseModel):
    tier_description: str = Field(alias="tierDescription")
    """A human-readable description of the pricing tier, including the spend range and percentage rate applied."""

    tier_rate: str = Field(alias="tierRate")
    """The percentage rate applied to Support-eligible spend within this pricing tier."""

    usage_slice: str = Field(alias="usageSlice")
    """The amount of Support-eligible spend that falls within this pricing tier."""

    tier_charge: str = Field(alias="tierCharge")
    """The Business Support charge amount calculated for this pricing tier."""

    charge_period_start_date: Optional[str] = Field(default=UNSET, alias="chargePeriodStartDate")
    """The start date of the charge period for this tier charge."""

    charge_period_end_date: Optional[str] = Field(default=UNSET, alias="chargePeriodEndDate")
    """The end date of the charge period for this tier charge."""


class BusinessSupportTierChargeDict(TypedDict):
    tier_description: str
    tier_rate: str
    usage_slice: str
    tier_charge: str
    charge_period_start_date: NotRequired[str]
    charge_period_end_date: NotRequired[str]
