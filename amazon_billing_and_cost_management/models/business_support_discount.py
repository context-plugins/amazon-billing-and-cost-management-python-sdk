from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BusinessSupportDiscount(SdkBaseModel):
    discount_amount: Optional[str] = Field(default=UNSET, alias="discountAmount")
    """The discount amount applied to the Business Support charge. This value is negative, representing a reduction in
    the charge."""

    discount_percentage: Optional[str] = Field(default=UNSET, alias="discountPercentage")
    """The discount percentage applied to the Business Support charge, expressed as a decimal (for example, 0.12 for a
    12% discount)."""

    discount_type: Optional[str] = Field(default=UNSET, alias="discountType")
    """The type of discount applied. Valid values: Distributor_Discount (a discount applied through a distributor
    arrangement), SPP_Discount (a discount applied through the Solution Provider Program)."""

    discount_source: Optional[str] = Field(default=UNSET, alias="discountSource")
    """The source or program through which the discount was applied."""


class BusinessSupportDiscountDict(TypedDict):
    discount_amount: NotRequired[str]
    discount_percentage: NotRequired[str]
    discount_type: NotRequired[str]
    discount_source: NotRequired[str]
