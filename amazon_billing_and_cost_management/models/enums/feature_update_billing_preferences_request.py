from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FeatureUpdateBillingPreferencesRequest(str, Enum):
    """The feature to update. Valid values: BILLING_ALERTS, RI_SHARING, CREDIT_SHARING, CREDIT_LEVEL_SHARING,
    CREDIT_PREFERENCE_OPTIONS. The history features (RI_SHARING_HISTORY and CREDIT_SHARING_HISTORY) are read-only and
    cannot be updated."""

    RI_SHARING = "RI_SHARING"
    RI_SHARING_HISTORY = "RI_SHARING_HISTORY"
    CREDIT_SHARING = "CREDIT_SHARING"
    CREDIT_SHARING_HISTORY = "CREDIT_SHARING_HISTORY"
    CREDIT_LEVEL_SHARING = "CREDIT_LEVEL_SHARING"
    BILLING_ALERTS = "BILLING_ALERTS"
    CREDIT_PREFERENCE_OPTIONS = "CREDIT_PREFERENCE_OPTIONS"

    __str__ = str.__str__


FeatureUpdateBillingPreferencesRequestOrStr: TypeAlias = Annotated[
    FeatureUpdateBillingPreferencesRequest | str, open_enum_validator(FeatureUpdateBillingPreferencesRequest)
]
