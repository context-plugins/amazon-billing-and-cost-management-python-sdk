from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.product import ProductOrStr
from .enums.savings_plan_payment_option import SavingsPlanPaymentOptionOrStr
from .enums.savings_plan_type_describe_savings_plans_offering_rates_request import (
    SavingsPlanTypeDescribeSavingsPlansOfferingRatesRequestOrStr,
)
from .enums.service_code_describe_savings_plans_offering_rates_request import (
    ServiceCodeDescribeSavingsPlansOfferingRatesRequestOrStr,
)
from .savings_plan_offering_rate_filter_element import (
    SavingsPlanOfferingRateFilterElement,
    SavingsPlanOfferingRateFilterElementDict,
)


class DescribeSavingsPlansOfferingRatesRequest(SdkBaseModel):
    savings_plan_offering_ids: Optional[list[str]] = Field(default=UNSET, alias="savingsPlanOfferingIds")
    """The IDs of the offerings."""

    savings_plan_payment_options: Optional[list[SavingsPlanPaymentOptionOrStr]] = Field(
        default=UNSET, alias="savingsPlanPaymentOptions"
    )
    """The payment options."""

    savings_plan_types: Optional[list[SavingsPlanTypeDescribeSavingsPlansOfferingRatesRequestOrStr]] = Field(
        default=UNSET, alias="savingsPlanTypes"
    )
    """The plan types."""

    products: Optional[list[ProductOrStr]] = UNSET
    """The Amazon Web Services products."""

    service_codes: Optional[list[ServiceCodeDescribeSavingsPlansOfferingRatesRequestOrStr]] = Field(
        default=UNSET, alias="serviceCodes"
    )
    """The services."""

    usage_types: Optional[list[str]] = Field(default=UNSET, alias="usageTypes")
    """The usage details of the line item in the billing report."""

    operations: Optional[list[str]] = UNSET
    """The specific Amazon Web Services operation for the line item in the billing report."""

    filters: Optional[list[SavingsPlanOfferingRateFilterElement]] = UNSET
    """The filters."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return with a single call. To retrieve additional results, make another call
    with the returned token value."""


class DescribeSavingsPlansOfferingRatesRequestDict(TypedDict):
    savings_plan_offering_ids: NotRequired[list[str]]
    savings_plan_payment_options: NotRequired[list[SavingsPlanPaymentOptionOrStr]]
    savings_plan_types: NotRequired[list[SavingsPlanTypeDescribeSavingsPlansOfferingRatesRequestOrStr]]
    products: NotRequired[list[ProductOrStr]]
    service_codes: NotRequired[list[ServiceCodeDescribeSavingsPlansOfferingRatesRequestOrStr]]
    usage_types: NotRequired[list[str]]
    operations: NotRequired[list[str]]
    filters: NotRequired[list[SavingsPlanOfferingRateFilterElementDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
