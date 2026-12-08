from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .procurement_portal_supplier import ProcurementPortalSupplier, ProcurementPortalSupplierDict


class ListProcurementPortalSuppliersResponse(SdkBaseModel):
    procurement_portal_suppliers: list[ProcurementPortalSupplier] = Field(alias="ProcurementPortalSuppliers")
    """The list of suppliers configured for the specified procurement portal."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next set of results, or null if there are no more results."""


class ListProcurementPortalSuppliersResponseDict(TypedDict):
    procurement_portal_suppliers: list[ProcurementPortalSupplierDict]
    next_token: NotRequired[str]
