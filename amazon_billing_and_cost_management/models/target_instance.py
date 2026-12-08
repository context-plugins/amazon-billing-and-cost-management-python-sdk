from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.platform_difference import PlatformDifferenceOrStr
from .resource_details import ResourceDetails, ResourceDetailsDict
from .resource_utilization import ResourceUtilization, ResourceUtilizationDict


class TargetInstance(SdkBaseModel):
    estimated_monthly_cost: Optional[str] = Field(default=UNSET, alias="EstimatedMonthlyCost")
    """The expected cost to operate this instance type on a monthly basis."""

    estimated_monthly_savings: Optional[str] = Field(default=UNSET, alias="EstimatedMonthlySavings")
    """The estimated savings that result from modification, on a monthly basis."""

    currency_code: Optional[str] = Field(default=UNSET, alias="CurrencyCode")
    """The currency code that Amazon Web Services used to calculate the costs for this instance."""

    default_target_instance: Optional[bool] = Field(default=UNSET, alias="DefaultTargetInstance")
    """Determines whether this recommendation is the defaulted Amazon Web Services recommendation."""

    resource_details: Optional[ResourceDetails] = Field(default=UNSET, alias="ResourceDetails")
    expected_resource_utilization: Optional[ResourceUtilization] = Field(
        default=UNSET, alias="ExpectedResourceUtilization"
    )
    platform_differences: Optional[list[PlatformDifferenceOrStr]] = Field(default=UNSET, alias="PlatformDifferences")
    """Explains the actions that you might need to take to successfully migrate your workloads from the current instance
    type to the recommended instance type."""


class TargetInstanceDict(TypedDict):
    estimated_monthly_cost: NotRequired[str]
    estimated_monthly_savings: NotRequired[str]
    currency_code: NotRequired[str]
    default_target_instance: NotRequired[bool]
    resource_details: NotRequired[ResourceDetailsDict]
    expected_resource_utilization: NotRequired[ResourceUtilizationDict]
    platform_differences: NotRequired[list[PlatformDifferenceOrStr]]
