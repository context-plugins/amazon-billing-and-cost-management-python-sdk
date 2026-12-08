from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.account_scope_recommendation_detail_data import AccountScopeRecommendationDetailDataOrStr
from .enums.lookback_period_in_days_get_savings_plans_purchase_recommendation_request import (
    LookbackPeriodInDaysGetSavingsPlansPurchaseRecommendationRequestOrStr,
)
from .enums.payment_option_get_savings_plans_purchase_recommendation_request import (
    PaymentOptionGetSavingsPlansPurchaseRecommendationRequestOrStr,
)
from .enums.savings_plans_type_aws_cost_explorer_service_recommendations_api import (
    SavingsPlansTypeAwsCostExplorerServiceRecommendationsApiOrStr,
)
from .enums.term_in_years_get_savings_plans_purchase_recommendation_request import (
    TermInYearsGetSavingsPlansPurchaseRecommendationRequestOrStr,
)
from .expression import Expression, ExpressionDict


class GetSavingsPlansPurchaseRecommendationRequest(SdkBaseModel):
    savings_plans_type: SavingsPlansTypeAwsCostExplorerServiceRecommendationsApiOrStr = Field(alias="SavingsPlansType")
    """The Savings Plans recommendation type that's requested."""

    term_in_years: TermInYearsGetSavingsPlansPurchaseRecommendationRequestOrStr = Field(alias="TermInYears")
    """The savings plan recommendation term that's used to generate these recommendations."""

    payment_option: PaymentOptionGetSavingsPlansPurchaseRecommendationRequestOrStr = Field(alias="PaymentOption")
    """The payment option that's used to generate these recommendations."""

    account_scope: Optional[AccountScopeRecommendationDetailDataOrStr] = Field(default=UNSET, alias="AccountScope")
    """The account scope that you want your recommendations for. Amazon Web Services calculates recommendations
    including the management account and member accounts if the value is set to PAYER. If the value is LINKED,
    recommendations are calculated for individual member accounts only."""

    next_page_token: Optional[str] = Field(default=UNSET, alias="NextPageToken")
    """The token to retrieve the next set of results. Amazon Web Services provides the token when the response from a
    previous call has more results than the maximum page size."""

    page_size: Optional[int] = Field(default=UNSET, alias="PageSize")
    """The number of recommendations that you want returned in a single response object."""

    lookback_period_in_days: LookbackPeriodInDaysGetSavingsPlansPurchaseRecommendationRequestOrStr = Field(
        alias="LookbackPeriodInDays"
    )
    """The lookback period that's used to generate the recommendation."""

    filter: Optional[Expression] = Field(default=UNSET, alias="Filter")


class GetSavingsPlansPurchaseRecommendationRequestDict(TypedDict):
    savings_plans_type: SavingsPlansTypeAwsCostExplorerServiceRecommendationsApiOrStr
    term_in_years: TermInYearsGetSavingsPlansPurchaseRecommendationRequestOrStr
    payment_option: PaymentOptionGetSavingsPlansPurchaseRecommendationRequestOrStr
    account_scope: NotRequired[AccountScopeRecommendationDetailDataOrStr]
    next_page_token: NotRequired[str]
    page_size: NotRequired[int]
    lookback_period_in_days: LookbackPeriodInDaysGetSavingsPlansPurchaseRecommendationRequestOrStr
    filter: NotRequired[ExpressionDict]
