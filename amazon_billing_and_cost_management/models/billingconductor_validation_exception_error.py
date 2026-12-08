from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .billingconductor_validation_exception_field import (
    BillingconductorValidationExceptionField,
    BillingconductorValidationExceptionFieldDict,
)
from .enums.reason_unknownoperation_cannotparse import ReasonUnknownoperationCannotparseOrStr


class BillingconductorValidationExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    reason: Optional[ReasonUnknownoperationCannotparseOrStr] = Field(default=UNSET, alias="Reason")
    """The reason the request's validation failed."""

    fields: Optional[list[BillingconductorValidationExceptionField]] = Field(default=UNSET, alias="Fields")
    """The fields that caused the error, if applicable."""


class BillingconductorValidationExceptionErrorDict(TypedDict):
    message: str
    reason: NotRequired[ReasonUnknownoperationCannotparseOrStr]
    fields: NotRequired[list[BillingconductorValidationExceptionFieldDict]]
