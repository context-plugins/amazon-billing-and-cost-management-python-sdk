from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CostTypes(SdkBaseModel):
    include_tax: Optional[bool] = Field(default=UNSET, alias="IncludeTax")
    """Specifies whether a budget includes taxes. The default value is true."""

    include_subscription: Optional[bool] = Field(default=UNSET, alias="IncludeSubscription")
    """Specifies whether a budget includes subscriptions. The default value is true."""

    use_blended: Optional[bool] = Field(default=UNSET, alias="UseBlended")
    """Specifies whether a budget uses a blended rate. The default value is false."""

    include_refund: Optional[bool] = Field(default=UNSET, alias="IncludeRefund")
    """Specifies whether a budget includes refunds. The default value is true."""

    include_credit: Optional[bool] = Field(default=UNSET, alias="IncludeCredit")
    """Specifies whether a budget includes credits. The default value is true."""

    include_upfront: Optional[bool] = Field(default=UNSET, alias="IncludeUpfront")
    """Specifies whether a budget includes upfront RI costs. The default value is true."""

    include_recurring: Optional[bool] = Field(default=UNSET, alias="IncludeRecurring")
    """Specifies whether a budget includes recurring fees such as monthly RI fees. The default value is true."""

    include_other_subscription: Optional[bool] = Field(default=UNSET, alias="IncludeOtherSubscription")
    """Specifies whether a budget includes non-RI subscription costs. The default value is true."""

    include_support: Optional[bool] = Field(default=UNSET, alias="IncludeSupport")
    """Specifies whether a budget includes support subscription fees. The default value is true."""

    include_discount: Optional[bool] = Field(default=UNSET, alias="IncludeDiscount")
    """Specifies whether a budget includes discounts. The default value is true."""

    use_amortized: Optional[bool] = Field(default=UNSET, alias="UseAmortized")
    """Specifies whether a budget uses the amortized rate. The default value is false."""


class CostTypesDict(TypedDict):
    include_tax: NotRequired[bool]
    include_subscription: NotRequired[bool]
    use_blended: NotRequired[bool]
    include_refund: NotRequired[bool]
    include_credit: NotRequired[bool]
    include_upfront: NotRequired[bool]
    include_recurring: NotRequired[bool]
    include_other_subscription: NotRequired[bool]
    include_support: NotRequired[bool]
    include_discount: NotRequired[bool]
    use_amortized: NotRequired[bool]
