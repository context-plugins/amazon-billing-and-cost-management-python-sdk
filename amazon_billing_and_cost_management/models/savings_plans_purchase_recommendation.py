from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.account_scope_savings_plans_purchase_recommendation import (
    AccountScopeSavingsPlansPurchaseRecommendationOrStr,
)
from .enums.lookback_period_in_days_savings_plans_purchase_recommendation import (
    LookbackPeriodInDaysSavingsPlansPurchaseRecommendationOrStr,
)
from .enums.payment_option_savings_plans_purchase_recommendation import (
    PaymentOptionSavingsPlansPurchaseRecommendationOrStr,
)
from .enums.savings_plans_type_savings_plans_purchase_recommendation import (
    SavingsPlansTypeSavingsPlansPurchaseRecommendationOrStr,
)
from .enums.term_in_years_savings_plans_purchase_recommendation import (
    TermInYearsSavingsPlansPurchaseRecommendationOrStr,
)
from .savings_plans_purchase_recommendation_detail import (
    SavingsPlansPurchaseRecommendationDetail,
    SavingsPlansPurchaseRecommendationDetailDict,
)
from .savings_plans_purchase_recommendation_summary import (
    SavingsPlansPurchaseRecommendationSummary,
    SavingsPlansPurchaseRecommendationSummaryDict,
)


class SavingsPlansPurchaseRecommendation(SdkBaseModel):
    account_scope: Optional[AccountScopeSavingsPlansPurchaseRecommendationOrStr] = Field(
        default=UNSET, alias="AccountScope"
    )
    """The account scope that you want your recommendations for. Amazon Web Services calculates recommendations that
    include the management account and member accounts if the value is set to PAYER. If the value is LINKED,
    recommendations are calculated for individual member accounts only."""

    savings_plans_type: Optional[SavingsPlansTypeSavingsPlansPurchaseRecommendationOrStr] = Field(
        default=UNSET, alias="SavingsPlansType"
    )
    """The requested Savings Plans recommendation type."""

    term_in_years: Optional[TermInYearsSavingsPlansPurchaseRecommendationOrStr] = Field(
        default=UNSET, alias="TermInYears"
    )
    """The Savings Plans recommendation term in years. It's used to generate the recommendation."""

    payment_option: Optional[PaymentOptionSavingsPlansPurchaseRecommendationOrStr] = Field(
        default=UNSET, alias="PaymentOption"
    )
    """The payment option that's used to generate the recommendation."""

    lookback_period_in_days: Optional[LookbackPeriodInDaysSavingsPlansPurchaseRecommendationOrStr] = Field(
        default=UNSET, alias="LookbackPeriodInDays"
    )
    """The lookback period in days that's used to generate the recommendation."""

    savings_plans_purchase_recommendation_details: Optional[list[SavingsPlansPurchaseRecommendationDetail]] = Field(
        default=UNSET, alias="SavingsPlansPurchaseRecommendationDetails"
    )
    """Details for the Savings Plans that we recommend that you purchase to cover existing Savings Plans eligible
    workloads."""

    savings_plans_purchase_recommendation_summary: Optional[SavingsPlansPurchaseRecommendationSummary] = Field(
        default=UNSET, alias="SavingsPlansPurchaseRecommendationSummary"
    )


class SavingsPlansPurchaseRecommendationDict(TypedDict):
    account_scope: NotRequired[AccountScopeSavingsPlansPurchaseRecommendationOrStr]
    savings_plans_type: NotRequired[SavingsPlansTypeSavingsPlansPurchaseRecommendationOrStr]
    term_in_years: NotRequired[TermInYearsSavingsPlansPurchaseRecommendationOrStr]
    payment_option: NotRequired[PaymentOptionSavingsPlansPurchaseRecommendationOrStr]
    lookback_period_in_days: NotRequired[LookbackPeriodInDaysSavingsPlansPurchaseRecommendationOrStr]
    savings_plans_purchase_recommendation_details: NotRequired[list[SavingsPlansPurchaseRecommendationDetailDict]]
    savings_plans_purchase_recommendation_summary: NotRequired[SavingsPlansPurchaseRecommendationSummaryDict]
