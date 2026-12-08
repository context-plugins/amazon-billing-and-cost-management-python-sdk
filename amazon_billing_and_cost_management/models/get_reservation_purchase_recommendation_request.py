from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.account_scope_recommendation_detail_data import AccountScopeRecommendationDetailDataOrStr
from .enums.lookback_period_in_days_aws_cost_explorer_service_recommendations_api import (
    LookbackPeriodInDaysAwsCostExplorerServiceRecommendationsApiOrStr,
)
from .enums.payment_option_aws_cost_explorer_service_recommendations_api import (
    PaymentOptionAwsCostExplorerServiceRecommendationsApiOrStr,
)
from .enums.term_in_years_aws_cost_explorer_service_recommendations_api import (
    TermInYearsAwsCostExplorerServiceRecommendationsApiOrStr,
)
from .expression import Expression, ExpressionDict
from .service_specification import ServiceSpecification, ServiceSpecificationDict


class GetReservationPurchaseRecommendationRequest(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The account ID that's associated with the recommendation."""

    service: str = Field(alias="Service")
    """The specific service that you want recommendations for."""

    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")
    account_scope: Optional[AccountScopeRecommendationDetailDataOrStr] = Field(default=UNSET, alias="AccountScope")
    """The account scope that you want your recommendations for. Amazon Web Services calculates recommendations
    including the management account and member accounts if the value is set to PAYER. If the value is LINKED,
    recommendations are calculated for individual member accounts only."""

    lookback_period_in_days: Optional[LookbackPeriodInDaysAwsCostExplorerServiceRecommendationsApiOrStr] = Field(
        default=UNSET, alias="LookbackPeriodInDays"
    )
    """The number of previous days that you want Amazon Web Services to consider when it calculates your
    recommendations."""

    term_in_years: Optional[TermInYearsAwsCostExplorerServiceRecommendationsApiOrStr] = Field(
        default=UNSET, alias="TermInYears"
    )
    """The reservation term that you want recommendations for."""

    payment_option: Optional[PaymentOptionAwsCostExplorerServiceRecommendationsApiOrStr] = Field(
        default=UNSET, alias="PaymentOption"
    )
    """The reservation purchase option that you want recommendations for."""

    service_specification: Optional[ServiceSpecification] = Field(default=UNSET, alias="ServiceSpecification")
    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The number of recommendations that you want returned in a single response object."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The pagination token that indicates the next set of results that you want to retrieve."""


class GetReservationPurchaseRecommendationRequestDict(TypedDict):
    account_id: NotRequired[str]
    service: str
    filter: NotRequired[ExpressionDict]
    account_scope: NotRequired[AccountScopeRecommendationDetailDataOrStr]
    lookback_period_in_days: NotRequired[LookbackPeriodInDaysAwsCostExplorerServiceRecommendationsApiOrStr]
    term_in_years: NotRequired[TermInYearsAwsCostExplorerServiceRecommendationsApiOrStr]
    payment_option: NotRequired[PaymentOptionAwsCostExplorerServiceRecommendationsApiOrStr]
    service_specification: NotRequired[ServiceSpecificationDict]
    page_size: NotRequired[int]
    next_page_token: NotRequired[str]
