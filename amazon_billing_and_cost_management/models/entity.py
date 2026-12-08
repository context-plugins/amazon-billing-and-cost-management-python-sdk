from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.billing_entity import BillingEntityOrStr


class Entity(SdkBaseModel):
    invoicing_entity: Optional[str] = Field(default=UNSET, alias="InvoicingEntity")
    """The name of the entity that issues the Amazon Web Services invoice."""

    billing_entity: Optional[BillingEntityOrStr] = Field(default=UNSET, alias="BillingEntity")
    """Helps you identify whether your invoices are for Amazon Web Services Marketplace or for purchases of other Amazon
    Web Services services."""


class EntityDict(TypedDict):
    invoicing_entity: NotRequired[str]
    billing_entity: NotRequired[BillingEntityOrStr]
