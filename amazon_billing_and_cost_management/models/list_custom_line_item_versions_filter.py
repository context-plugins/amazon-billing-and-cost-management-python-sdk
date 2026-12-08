from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_custom_line_item_versions_billing_period_range_filter import (
    ListCustomLineItemVersionsBillingPeriodRangeFilter,
    ListCustomLineItemVersionsBillingPeriodRangeFilterDict,
)


class ListCustomLineItemVersionsFilter(SdkBaseModel):
    billing_period_range: Optional[ListCustomLineItemVersionsBillingPeriodRangeFilter] = Field(
        default=UNSET, alias="BillingPeriodRange"
    )


class ListCustomLineItemVersionsFilterDict(TypedDict):
    billing_period_range: NotRequired[ListCustomLineItemVersionsBillingPeriodRangeFilterDict]
