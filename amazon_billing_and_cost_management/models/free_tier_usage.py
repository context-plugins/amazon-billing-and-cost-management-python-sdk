from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FreeTierUsage(SdkBaseModel):
    service: Optional[str] = UNSET
    """The name of the Amazon Web Services service providing the Free Tier offer. For example, this can be Amazon
    Elastic Compute Cloud."""

    operation: Optional[str] = UNSET
    """Describes usageType more granularly with the specific Amazon Web Services service API operation. For example,
    this can be the RunInstances API operation for Amazon Elastic Compute Cloud."""

    usage_type: Optional[str] = Field(default=UNSET, alias="usageType")
    """Describes the usage details of the offer. For example, this might be Global-BoxUsage:freetrial."""

    region: Optional[str] = UNSET
    """Describes the Amazon Web Services Region for which this offer is applicable"""

    actual_usage_amount: Optional[float] = Field(default=UNSET, alias="actualUsageAmount")
    """Describes the actual usage accrued month-to-day (MTD) that you've used so far."""

    forecasted_usage_amount: Optional[float] = Field(default=UNSET, alias="forecastedUsageAmount")
    """Describes the forecasted usage by the month that you're expected to use."""

    limit: Optional[float] = UNSET
    """Describes the maximum usage allowed in Free Tier."""

    unit: Optional[str] = UNSET
    """Describes the unit of the usageType, such as Hrs."""

    description: Optional[str] = UNSET
    """The description of the Free Tier offer."""

    free_tier_type: Optional[str] = Field(default=UNSET, alias="freeTierType")
    """Describes the type of the Free Tier offer. For example, the offer can be "12 Months Free", "Always Free", and
    "Free Trial"."""


class FreeTierUsageDict(TypedDict):
    service: NotRequired[str]
    operation: NotRequired[str]
    usage_type: NotRequired[str]
    region: NotRequired[str]
    actual_usage_amount: NotRequired[float]
    forecasted_usage_amount: NotRequired[float]
    limit: NotRequired[float]
    unit: NotRequired[str]
    description: NotRequired[str]
    free_tier_type: NotRequired[str]
