from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Impact(SdkBaseModel):
    max_impact: float = Field(alias="MaxImpact")
    """The maximum dollar value that's observed for an anomaly."""

    total_impact: Optional[float] = Field(default=UNSET, alias="TotalImpact")
    """The cumulative dollar difference between the total actual spend and total expected spend. It is calculated as
    TotalActualSpend - TotalExpectedSpend."""

    total_actual_spend: Optional[float] = Field(default=UNSET, alias="TotalActualSpend")
    """The cumulative dollar amount that was actually spent during the anomaly."""

    total_expected_spend: Optional[float] = Field(default=UNSET, alias="TotalExpectedSpend")
    """The cumulative dollar amount that was expected to be spent during the anomaly. It is calculated using advanced
    machine learning models to determine the typical spending pattern based on historical data for a customer."""

    total_impact_percentage: Optional[float] = Field(default=UNSET, alias="TotalImpactPercentage")
    """The cumulative percentage difference between the total actual spend and total expected spend. It is calculated as
    (TotalImpact / TotalExpectedSpend) * 100. When TotalExpectedSpend is zero, this field is omitted. Expected spend can
    be zero in situations such as when you start to use a service for the first time."""


class ImpactDict(TypedDict):
    max_impact: float
    total_impact: NotRequired[float]
    total_actual_spend: NotRequired[float]
    total_expected_spend: NotRequired[float]
    total_impact_percentage: NotRequired[float]
