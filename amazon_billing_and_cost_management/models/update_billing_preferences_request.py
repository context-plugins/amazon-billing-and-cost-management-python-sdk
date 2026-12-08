from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .billing_preference_for_key import BillingPreferenceForKey, BillingPreferenceForKeyDict
from .enums.feature_update_billing_preferences_request import FeatureUpdateBillingPreferencesRequestOrStr


class UpdateBillingPreferencesRequest(SdkBaseModel):
    feature: FeatureUpdateBillingPreferencesRequestOrStr
    """The feature to update. Valid values: BILLING_ALERTS, RI_SHARING, CREDIT_SHARING, CREDIT_LEVEL_SHARING,
    CREDIT_PREFERENCE_OPTIONS. The history features (RI_SHARING_HISTORY and CREDIT_SHARING_HISTORY) are read-only and
    cannot be updated."""

    billing_preferences_per_key: list[BillingPreferenceForKey] = Field(alias="billingPreferencesPerKey")
    """Key/value pairs to apply. All keys in a single request must be valid for the specified feature and must not be
    duplicated. For CREDIT_PREFERENCE_OPTIONS, all keys must reference the same creditId."""


class UpdateBillingPreferencesRequestDict(TypedDict):
    feature: FeatureUpdateBillingPreferencesRequestOrStr
    billing_preferences_per_key: list[BillingPreferenceForKeyDict]
