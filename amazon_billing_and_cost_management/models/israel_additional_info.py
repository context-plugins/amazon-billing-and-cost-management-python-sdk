from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.customer_type import CustomerTypeOrStr
from .enums.dealer_type import DealerTypeOrStr


class IsraelAdditionalInfo(SdkBaseModel):
    dealer_type: DealerTypeOrStr = Field(alias="dealerType")
    """Dealer type for your TRN in Israel. If you're not a local authorized dealer with an Israeli VAT ID, specify your
    tax identification number so that Amazon Web Services can send you a compliant tax invoice."""

    customer_type: CustomerTypeOrStr = Field(alias="customerType")
    """Customer type for your TRN in Israel. The value can be Business or Individual. Use Businessfor entities such as
    not-for-profit and financial institutions."""


class IsraelAdditionalInfoDict(TypedDict):
    dealer_type: DealerTypeOrStr
    customer_type: CustomerTypeOrStr
