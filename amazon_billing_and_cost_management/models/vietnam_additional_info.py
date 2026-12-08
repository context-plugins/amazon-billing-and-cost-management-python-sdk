from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VietnamAdditionalInfo(SdkBaseModel):
    enterprise_identification_number: Optional[str] = Field(default=UNSET, alias="enterpriseIdentificationNumber")
    """The enterprise identification number for tax registration. This field must be provided for successful API
    operation."""

    electronic_transaction_code_number: Optional[str] = Field(default=UNSET, alias="electronicTransactionCodeNumber")
    """The electronic transaction code number on the tax return document. This field must be provided for successful API
    operation."""

    payment_voucher_number: Optional[str] = Field(default=UNSET, alias="paymentVoucherNumber")
    """The payment voucher number on the tax return payment document. This field must be provided for successful API
    operation."""

    payment_voucher_number_date: Optional[str] = Field(default=UNSET, alias="paymentVoucherNumberDate")
    """The date on the tax return payment document. This field must be provided for successful API operation."""


class VietnamAdditionalInfoDict(TypedDict):
    enterprise_identification_number: NotRequired[str]
    electronic_transaction_code_number: NotRequired[str]
    payment_voucher_number: NotRequired[str]
    payment_voucher_number_date: NotRequired[str]
