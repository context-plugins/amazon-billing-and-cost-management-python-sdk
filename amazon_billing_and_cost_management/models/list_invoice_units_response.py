from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invoice_unit import InvoiceUnit, InvoiceUnitDict


class ListInvoiceUnitsResponse(SdkBaseModel):
    invoice_units: Optional[list[InvoiceUnit]] = Field(default=UNSET, alias="InvoiceUnits")
    """An invoice unit is a set of mutually exclusive accounts that correspond to your business entity."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The next token used to indicate where the returned list should start from."""


class ListInvoiceUnitsResponseDict(TypedDict):
    invoice_units: NotRequired[list[InvoiceUnitDict]]
    next_token: NotRequired[str]
