from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.customer_type_italy_additional_info import CustomerTypeItalyAdditionalInfoOrStr


class ItalyAdditionalInfo(SdkBaseModel):
    sdi_account_id: Optional[str] = Field(default=UNSET, alias="sdiAccountId")
    """Additional tax information to specify for a TRN in Italy. Use CodiceDestinatario to receive your invoices via web
    service (API) or FTP."""

    cig_number: Optional[str] = Field(default=UNSET, alias="cigNumber")
    """The tender procedure identification code."""

    cup_number: Optional[str] = Field(default=UNSET, alias="cupNumber")
    """Additional tax information to specify for a TRN in Italy. This is managed by the Interministerial Committee for
    Economic Planning (CIPE) which characterizes every public investment project (Individual Project Code)."""

    tax_code: Optional[str] = Field(default=UNSET, alias="taxCode")
    """List of service tax codes for your TRN in Italy. You can use your customer tax code as part of a VAT Group."""

    customer_type: Optional[CustomerTypeItalyAdditionalInfoOrStr] = Field(default=UNSET, alias="customerType")
    """The customer type for tax registration in Italy. Valid values are Business or Individual."""


class ItalyAdditionalInfoDict(TypedDict):
    sdi_account_id: NotRequired[str]
    cig_number: NotRequired[str]
    cup_number: NotRequired[str]
    tax_code: NotRequired[str]
    customer_type: NotRequired[CustomerTypeItalyAdditionalInfoOrStr]
