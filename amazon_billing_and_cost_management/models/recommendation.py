from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cost_optimization_hub_tag import CostOptimizationHubTag, CostOptimizationHubTagDict
from .enums.source import SourceOrStr


class Recommendation(SdkBaseModel):
    recommendation_id: Optional[str] = Field(default=UNSET, alias="recommendationId")
    """The ID for the recommendation."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account to which the recommendation applies."""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region of the resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The resource ID for the recommendation."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The Amazon Resource Name (ARN) for the recommendation."""

    current_resource_type: Optional[str] = Field(default=UNSET, alias="currentResourceType")
    """The current resource type."""

    recommended_resource_type: Optional[str] = Field(default=UNSET, alias="recommendedResourceType")
    """The recommended resource type."""

    estimated_monthly_savings: Optional[float] = Field(default=UNSET, alias="estimatedMonthlySavings")
    """The estimated monthly savings amount for the recommendation."""

    estimated_savings_percentage: Optional[float] = Field(default=UNSET, alias="estimatedSavingsPercentage")
    """The estimated savings percentage relative to the total cost over the cost calculation lookback period."""

    estimated_monthly_cost: Optional[float] = Field(default=UNSET, alias="estimatedMonthlyCost")
    """The estimated monthly cost of the current resource. For Reserved Instances and Savings Plans, it refers to the
    cost for eligible usage."""

    currency_code: Optional[str] = Field(default=UNSET, alias="currencyCode")
    """The currency code used for the recommendation."""

    implementation_effort: Optional[str] = Field(default=UNSET, alias="implementationEffort")
    """The effort required to implement the recommendation."""

    restart_needed: Optional[bool] = Field(default=UNSET, alias="restartNeeded")
    """Whether or not implementing the recommendation requires a restart."""

    action_type: Optional[str] = Field(default=UNSET, alias="actionType")
    """The type of tasks that can be carried out by this action."""

    rollback_possible: Optional[bool] = Field(default=UNSET, alias="rollbackPossible")
    """Whether or not implementing the recommendation can be rolled back."""

    current_resource_summary: Optional[str] = Field(default=UNSET, alias="currentResourceSummary")
    """Describes the current resource."""

    recommended_resource_summary: Optional[str] = Field(default=UNSET, alias="recommendedResourceSummary")
    """Describes the recommended resource."""

    last_refresh_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRefreshTimestamp")
    """The time when the recommendation was last generated."""

    recommendation_lookback_period_in_days: Optional[int] = Field(
        default=UNSET, alias="recommendationLookbackPeriodInDays"
    )
    """The lookback period that's used to generate the recommendation."""

    source: Optional[SourceOrStr] = UNSET
    """The source of the recommendation."""

    tags: Optional[list[CostOptimizationHubTag]] = UNSET
    """A list of tags assigned to the recommendation."""


class RecommendationDict(TypedDict):
    recommendation_id: NotRequired[str]
    account_id: NotRequired[str]
    region: NotRequired[str]
    resource_id: NotRequired[str]
    resource_arn: NotRequired[str]
    current_resource_type: NotRequired[str]
    recommended_resource_type: NotRequired[str]
    estimated_monthly_savings: NotRequired[float]
    estimated_savings_percentage: NotRequired[float]
    estimated_monthly_cost: NotRequired[float]
    currency_code: NotRequired[str]
    implementation_effort: NotRequired[str]
    restart_needed: NotRequired[bool]
    action_type: NotRequired[str]
    rollback_possible: NotRequired[bool]
    current_resource_summary: NotRequired[str]
    recommended_resource_summary: NotRequired[str]
    last_refresh_timestamp: NotRequired[RFC3339DateTime]
    recommendation_lookback_period_in_days: NotRequired[int]
    source: NotRequired[SourceOrStr]
    tags: NotRequired[list[CostOptimizationHubTagDict]]
