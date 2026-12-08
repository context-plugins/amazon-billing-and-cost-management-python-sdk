from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_aws_cost_explorer_service_invoice_unit_api import ReasonAwsCostExplorerServiceInvoiceUnitApiOrStr
from .invoicing_validation_exception_field import (
    InvoicingValidationExceptionField,
    InvoicingValidationExceptionFieldDict,
)


class InvoicingValidationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """You don't have sufficient access to perform this action."""

    reason: Optional[ReasonAwsCostExplorerServiceInvoiceUnitApiOrStr] = UNSET
    """You don't have sufficient access to perform this action."""

    field_list: Optional[list[InvoicingValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """The input fails to satisfy the constraints specified by an Amazon Web Services service."""


class InvoicingValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    resource_name: NotRequired[str]
    reason: NotRequired[ReasonAwsCostExplorerServiceInvoiceUnitApiOrStr]
    field_list: NotRequired[list[InvoicingValidationExceptionFieldDict]]
