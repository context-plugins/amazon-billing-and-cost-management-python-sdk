from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cost_optimization_hub_resource_details import (
    CostOptimizationHubResourceDetails,
    CostOptimizationHubResourceDetailsDict,
)
from .cost_optimization_hub_tag import CostOptimizationHubTag, CostOptimizationHubTagDict
from .enums.action_type_get_recommendation_response import ActionTypeGetRecommendationResponseOrStr
from .enums.current_resource_type import CurrentResourceTypeOrStr
from .enums.implementation_effort_get_recommendation_response import ImplementationEffortGetRecommendationResponseOrStr
from .enums.recommended_resource_type import RecommendedResourceTypeOrStr
from .enums.source import SourceOrStr


class GetRecommendationResponse(SdkBaseModel):
    recommendation_id: Optional[str] = Field(default=UNSET, alias="recommendationId")
    """The ID for the recommendation."""

    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The unique identifier for the resource. This is the same as the Amazon Resource Name (ARN), if available."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The account to which the recommendation applies."""

    currency_code: Optional[str] = Field(default=UNSET, alias="currencyCode")
    """The currency code used for the recommendation."""

    recommendation_lookback_period_in_days: Optional[int] = Field(
        default=UNSET, alias="recommendationLookbackPeriodInDays"
    )
    """The lookback period that's used to generate the recommendation."""

    cost_calculation_lookback_period_in_days: Optional[int] = Field(
        default=UNSET, alias="costCalculationLookbackPeriodInDays"
    )
    """The lookback period used to calculate cost impact for a recommendation."""

    estimated_savings_percentage: Optional[float] = Field(default=UNSET, alias="estimatedSavingsPercentage")
    """The estimated savings percentage relative to the total cost over the cost calculation lookback period."""

    estimated_savings_over_cost_calculation_lookback_period: Optional[float] = Field(
        default=UNSET, alias="estimatedSavingsOverCostCalculationLookbackPeriod"
    )
    """The estimated savings amount over the lookback period used to calculate cost impact for a recommendation."""

    current_resource_type: Optional[CurrentResourceTypeOrStr] = Field(default=UNSET, alias="currentResourceType")
    """The type of resource."""

    recommended_resource_type: Optional[RecommendedResourceTypeOrStr] = Field(
        default=UNSET, alias="recommendedResourceType"
    )
    """The resource type of the recommendation."""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region of the resource."""

    source: Optional[SourceOrStr] = UNSET
    """The source of the recommendation."""

    last_refresh_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastRefreshTimestamp")
    """The time when the recommendation was last generated."""

    estimated_monthly_savings: Optional[float] = Field(default=UNSET, alias="estimatedMonthlySavings")
    """The estimated monthly savings amount for the recommendation."""

    estimated_monthly_cost: Optional[float] = Field(default=UNSET, alias="estimatedMonthlyCost")
    """The estimated monthly cost of the current resource. For Reserved Instances and Savings Plans, it refers to the
    cost for eligible usage."""

    implementation_effort: Optional[ImplementationEffortGetRecommendationResponseOrStr] = Field(
        default=UNSET, alias="implementationEffort"
    )
    """The effort required to implement the recommendation."""

    restart_needed: Optional[bool] = Field(default=UNSET, alias="restartNeeded")
    """Whether or not implementing the recommendation requires a restart."""

    action_type: Optional[ActionTypeGetRecommendationResponseOrStr] = Field(default=UNSET, alias="actionType")
    """The type of action you can take by adopting the recommendation."""

    rollback_possible: Optional[bool] = Field(default=UNSET, alias="rollbackPossible")
    """Whether or not implementing the recommendation can be rolled back."""

    current_resource_details: Optional[CostOptimizationHubResourceDetails] = Field(
        default=UNSET, alias="currentResourceDetails"
    )
    """Exactly one member is set."""

    recommended_resource_details: Optional[CostOptimizationHubResourceDetails] = Field(
        default=UNSET, alias="recommendedResourceDetails"
    )
    """Exactly one member is set."""

    tags: Optional[list[CostOptimizationHubTag]] = UNSET
    """A list of tags associated with the resource for which the recommendation exists."""


class GetRecommendationResponseDict(TypedDict):
    recommendation_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_arn: NotRequired[str]
    account_id: NotRequired[str]
    currency_code: NotRequired[str]
    recommendation_lookback_period_in_days: NotRequired[int]
    cost_calculation_lookback_period_in_days: NotRequired[int]
    estimated_savings_percentage: NotRequired[float]
    estimated_savings_over_cost_calculation_lookback_period: NotRequired[float]
    current_resource_type: NotRequired[CurrentResourceTypeOrStr]
    recommended_resource_type: NotRequired[RecommendedResourceTypeOrStr]
    region: NotRequired[str]
    source: NotRequired[SourceOrStr]
    last_refresh_timestamp: NotRequired[RFC3339DateTime]
    estimated_monthly_savings: NotRequired[float]
    estimated_monthly_cost: NotRequired[float]
    implementation_effort: NotRequired[ImplementationEffortGetRecommendationResponseOrStr]
    restart_needed: NotRequired[bool]
    action_type: NotRequired[ActionTypeGetRecommendationResponseOrStr]
    rollback_possible: NotRequired[bool]
    current_resource_details: NotRequired[CostOptimizationHubResourceDetailsDict]
    recommended_resource_details: NotRequired[CostOptimizationHubResourceDetailsDict]
    tags: NotRequired[list[CostOptimizationHubTagDict]]
