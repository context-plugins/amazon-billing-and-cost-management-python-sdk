from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FeatureGetBillingPreferencesRequest(str, Enum):
    RI_SHARING = "RI_SHARING"
    RI_SHARING_HISTORY = "RI_SHARING_HISTORY"
    CREDIT_SHARING = "CREDIT_SHARING"
    CREDIT_SHARING_HISTORY = "CREDIT_SHARING_HISTORY"
    CREDIT_LEVEL_SHARING = "CREDIT_LEVEL_SHARING"
    BILLING_ALERTS = "BILLING_ALERTS"
    CREDIT_PREFERENCE_OPTIONS = "CREDIT_PREFERENCE_OPTIONS"

    __str__ = str.__str__


FeatureGetBillingPreferencesRequestOrStr: TypeAlias = Annotated[
    FeatureGetBillingPreferencesRequest | str, open_enum_validator(FeatureGetBillingPreferencesRequest)
]
