from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billing_period import BillingPeriod, BillingPeriodDict
from .enums.feature import FeatureOrStr
from .enums.value import ValueOrStr


class BillingPreferenceSummary(SdkBaseModel):
    feature: FeatureOrStr
    """The feature this preference belongs to."""

    key: str
    """The preference key. Format depends on the feature."""

    value: ValueOrStr
    """The preference value. Valid values: ENABLED or DISABLED."""

    account_name: Optional[str] = Field(default=UNSET, alias="accountName")
    """The display name of the account. Populated together with accountId; null otherwise."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The associated Amazon Web Services account ID. Populated for account-list keys; null otherwise."""

    billing_period: Optional[BillingPeriod] = Field(default=UNSET, alias="billingPeriod")


class BillingPreferenceSummaryDict(TypedDict):
    feature: FeatureOrStr
    key: str
    value: ValueOrStr
    account_name: NotRequired[str]
    account_id: NotRequired[str]
    billing_period: NotRequired[BillingPeriodDict]
