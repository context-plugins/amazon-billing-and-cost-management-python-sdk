from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_non_member_present import ReasonNonMemberPresentOrStr
from .invoicing_validation_exception_field import (
    InvoicingValidationExceptionField,
    InvoicingValidationExceptionFieldDict,
)


class InvoicingValidationExceptionErrorAwsCostExplorerServiceOperationsApi(SdkBaseModel):
    message: Optional[str] = UNSET
    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """You don't have sufficient access to perform this action."""

    reason: Optional[ReasonNonMemberPresentOrStr] = UNSET
    """You don't have sufficient access to perform this action."""

    field_list: Optional[list[InvoicingValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """The input fails to satisfy the constraints specified by an Amazon Web Services service."""


class InvoicingValidationExceptionErrorAwsCostExplorerServiceOperationsApiDict(TypedDict):
    message: NotRequired[str]
    resource_name: NotRequired[str]
    reason: NotRequired[ReasonNonMemberPresentOrStr]
    field_list: NotRequired[list[InvoicingValidationExceptionFieldDict]]
