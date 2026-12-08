from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_describe_savings_plans_offerings_request import CurrencyDescribeSavingsPlansOfferingsRequestOrStr
from .enums.payment_option_describe_savings_plans_offerings_request import (
    PaymentOptionDescribeSavingsPlansOfferingsRequestOrStr,
)
from .enums.plan_type_describe_savings_plans_offerings_request import PlanTypeDescribeSavingsPlansOfferingsRequestOrStr
from .enums.product_type import ProductTypeOrStr
from .savings_plan_offering_filter_element import SavingsPlanOfferingFilterElement, SavingsPlanOfferingFilterElementDict


class DescribeSavingsPlansOfferingsRequest(SdkBaseModel):
    offering_ids: Optional[list[str]] = Field(default=UNSET, alias="offeringIds")
    """The IDs of the offerings."""

    payment_options: Optional[list[PaymentOptionDescribeSavingsPlansOfferingsRequestOrStr]] = Field(
        default=UNSET, alias="paymentOptions"
    )
    """The payment options."""

    product_type: Optional[ProductTypeOrStr] = Field(default=UNSET, alias="productType")
    """The product type."""

    plan_types: Optional[list[PlanTypeDescribeSavingsPlansOfferingsRequestOrStr]] = Field(
        default=UNSET, alias="planTypes"
    )
    """The plan types."""

    durations: Optional[list[int]] = UNSET
    """The duration, in seconds."""

    currencies: Optional[list[CurrencyDescribeSavingsPlansOfferingsRequestOrStr]] = UNSET
    """The currencies."""

    descriptions: Optional[list[str]] = UNSET
    """The descriptions."""

    service_codes: Optional[list[str]] = Field(default=UNSET, alias="serviceCodes")
    """The services."""

    usage_types: Optional[list[str]] = Field(default=UNSET, alias="usageTypes")
    """The usage details of the line item in the billing report."""

    operations: Optional[list[str]] = UNSET
    """The specific Amazon Web Services operation for the line item in the billing report."""

    filters: Optional[list[SavingsPlanOfferingFilterElement]] = UNSET
    """The filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return with a single call. To retrieve additional results, make another call
    with the returned token value."""


class DescribeSavingsPlansOfferingsRequestDict(TypedDict):
    offering_ids: NotRequired[list[str]]
    payment_options: NotRequired[list[PaymentOptionDescribeSavingsPlansOfferingsRequestOrStr]]
    product_type: NotRequired[ProductTypeOrStr]
    plan_types: NotRequired[list[PlanTypeDescribeSavingsPlansOfferingsRequestOrStr]]
    durations: NotRequired[list[int]]
    currencies: NotRequired[list[CurrencyDescribeSavingsPlansOfferingsRequestOrStr]]
    descriptions: NotRequired[list[str]]
    service_codes: NotRequired[list[str]]
    usage_types: NotRequired[list[str]]
    operations: NotRequired[list[str]]
    filters: NotRequired[list[SavingsPlanOfferingFilterElementDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
