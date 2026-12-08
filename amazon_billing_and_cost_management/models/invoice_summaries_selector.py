from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.resource_type_invoice_summaries_selector import ResourceTypeInvoiceSummariesSelectorOrStr


class InvoiceSummariesSelector(SdkBaseModel):
    resource_type: ResourceTypeInvoiceSummariesSelectorOrStr = Field(alias="ResourceType")
    """The query identifier type (INVOICE_ID or ACCOUNT_ID)."""

    value: str = Field(alias="Value")
    """The value of the query identifier."""


class InvoiceSummariesSelectorDict(TypedDict):
    resource_type: ResourceTypeInvoiceSummariesSelectorOrStr
    value: str
