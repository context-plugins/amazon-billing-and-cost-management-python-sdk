from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_feature_filter import BillingFeatureFilter, BillingFeatureFilterDict
from .enums.feature_get_billing_preferences_request import FeatureGetBillingPreferencesRequestOrStr


class GetBillingPreferencesRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token from a previous response. Pass the value returned in nextToken to retrieve the next page of
    results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of records to return per page. Range: 1 to 50. Default: 50."""

    features: list[FeatureGetBillingPreferencesRequestOrStr]
    """The feature to retrieve. Specify exactly one value. Valid values: BILLING_ALERTS, RI_SHARING, RI_SHARING_HISTORY,
    CREDIT_SHARING, CREDIT_SHARING_HISTORY, CREDIT_LEVEL_SHARING, CREDIT_PREFERENCE_OPTIONS."""

    filters: Optional[list[BillingFeatureFilter]] = UNSET
    """Filters to narrow results. Specify exactly one filter when supplied. The supported filter name is PREFERENCE_KEY,
    which accepts 1 to 10 values to match preference keys."""


class GetBillingPreferencesRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    features: list[FeatureGetBillingPreferencesRequestOrStr]
    filters: NotRequired[list[BillingFeatureFilterDict]]
