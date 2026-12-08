from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_details import ResourceDetails, ResourceDetailsDict
from .resource_utilization import ResourceUtilization, ResourceUtilizationDict
from .tag_values import TagValues, TagValuesDict


class CurrentInstance(SdkBaseModel):
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """Resource ID of the current instance."""

    instance_name: Optional[str] = Field(default=UNSET, alias="InstanceName")
    """The name that you given an instance. This field shows as blank if you haven't given the instance a name."""

    tags: Optional[list[TagValues]] = Field(default=UNSET, alias="Tags")
    """Cost allocation resource tags that are applied to the instance."""

    resource_details: Optional[ResourceDetails] = Field(default=UNSET, alias="ResourceDetails")
    resource_utilization: Optional[ResourceUtilization] = Field(default=UNSET, alias="ResourceUtilization")
    reservation_covered_hours_in_lookback_period: Optional[str] = Field(
        default=UNSET, alias="ReservationCoveredHoursInLookbackPeriod"
    )
    """The number of hours during the lookback period that's covered by reservations."""

    savings_plans_covered_hours_in_lookback_period: Optional[str] = Field(
        default=UNSET, alias="SavingsPlansCoveredHoursInLookbackPeriod"
    )
    """The number of hours during the lookback period that's covered by Savings Plans."""

    on_demand_hours_in_lookback_period: Optional[str] = Field(default=UNSET, alias="OnDemandHoursInLookbackPeriod")
    """The number of hours during the lookback period that's billed at On-Demand rates."""

    total_running_hours_in_lookback_period: Optional[str] = Field(
        default=UNSET, alias="TotalRunningHoursInLookbackPeriod"
    )
    """The total number of hours that the instance ran during the lookback period."""

    monthly_cost: Optional[str] = Field(default=UNSET, alias="MonthlyCost")
    """The current On-Demand cost of operating this instance on a monthly basis."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code that Amazon Web Services used to calculate the costs for this instance."""


class CurrentInstanceDict(TypedDict):
    resource_id: NotRequired[str]
    instance_name: NotRequired[str]
    tags: NotRequired[list[TagValuesDict]]
    resource_details: NotRequired[ResourceDetailsDict]
    resource_utilization: NotRequired[ResourceUtilizationDict]
    reservation_covered_hours_in_lookback_period: NotRequired[str]
    savings_plans_covered_hours_in_lookback_period: NotRequired[str]
    on_demand_hours_in_lookback_period: NotRequired[str]
    total_running_hours_in_lookback_period: NotRequired[str]
    monthly_cost: NotRequired[str]
    currency_code: NotRequired[str]
