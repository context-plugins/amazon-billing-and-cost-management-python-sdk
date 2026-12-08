from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProcurementPortalPreferenceSelector(SdkBaseModel):
    invoice_unit_arns: Optional[list[str]] = Field(default=UNSET, alias="InvoiceUnitArns")
    """The Amazon Resource Name (ARN) of invoice unit identifiers to which this preference applies."""

    seller_of_records: Optional[list[str]] = Field(default=UNSET, alias="SellerOfRecords")
    """The list of seller of record IDs to which this preference applies."""


class ProcurementPortalPreferenceSelectorDict(TypedDict):
    invoice_unit_arns: NotRequired[list[str]]
    seller_of_records: NotRequired[list[str]]
