from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.account_scope_reservation_purchase_recommendation import AccountScopeReservationPurchaseRecommendationOrStr
from .enums.lookback_period_in_days_reservation_purchase_recommendation import (
    LookbackPeriodInDaysReservationPurchaseRecommendationOrStr,
)
from .enums.payment_option_reservation_purchase_recommendation import (
    PaymentOptionReservationPurchaseRecommendationOrStr,
)
from .enums.term_in_years_reservation_purchase_recommendation import TermInYearsReservationPurchaseRecommendationOrStr
from .reservation_purchase_recommendation_detail import (
    ReservationPurchaseRecommendationDetail,
    ReservationPurchaseRecommendationDetailDict,
)
from .reservation_purchase_recommendation_summary import (
    ReservationPurchaseRecommendationSummary,
    ReservationPurchaseRecommendationSummaryDict,
)
from .service_specification import ServiceSpecification, ServiceSpecificationDict


class ReservationPurchaseRecommendation(SdkBaseModel):
    account_scope: Optional[AccountScopeReservationPurchaseRecommendationOrStr] = Field(
        default=UNSET, alias="AccountScope"
    )
    """The account scope that Amazon Web Services recommends that you purchase this instance for. For example, you can
    purchase this reservation for an entire organization in Amazon Web Services Organizations."""

    lookback_period_in_days: Optional[LookbackPeriodInDaysReservationPurchaseRecommendationOrStr] = Field(
        default=UNSET, alias="LookbackPeriodInDays"
    )
    """How many days of previous usage that Amazon Web Services considers when making this recommendation."""

    term_in_years: Optional[TermInYearsReservationPurchaseRecommendationOrStr] = Field(
        default=UNSET, alias="TermInYears"
    )
    """The term of the reservation that you want recommendations for, in years."""

    payment_option: Optional[PaymentOptionReservationPurchaseRecommendationOrStr] = Field(
        default=UNSET, alias="PaymentOption"
    )
    """The payment option for the reservation (for example, AllUpfront or NoUpfront)."""

    service_specification: Optional[ServiceSpecification] = Field(default=UNSET, alias="ServiceSpecification")
    recommendation_details: Optional[list[ReservationPurchaseRecommendationDetail]] = Field(
        default=UNSET, alias="RecommendationDetails"
    )
    """Details about the recommended purchases."""

    recommendation_summary: Optional[ReservationPurchaseRecommendationSummary] = Field(
        default=UNSET, alias="RecommendationSummary"
    )


class ReservationPurchaseRecommendationDict(TypedDict):
    account_scope: NotRequired[AccountScopeReservationPurchaseRecommendationOrStr]
    lookback_period_in_days: NotRequired[LookbackPeriodInDaysReservationPurchaseRecommendationOrStr]
    term_in_years: NotRequired[TermInYearsReservationPurchaseRecommendationOrStr]
    payment_option: NotRequired[PaymentOptionReservationPurchaseRecommendationOrStr]
    service_specification: NotRequired[ServiceSpecificationDict]
    recommendation_details: NotRequired[list[ReservationPurchaseRecommendationDetailDict]]
    recommendation_summary: NotRequired[ReservationPurchaseRecommendationSummaryDict]
