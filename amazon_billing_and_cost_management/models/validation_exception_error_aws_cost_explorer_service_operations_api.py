from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_other import ReasonOtherOrStr
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionErrorAwsCostExplorerServiceOperationsApi(SdkBaseModel):
    message: str
    reason: ReasonOtherOrStr
    """The input fails to satisfy the constraints specified by an Amazon Web Services service."""

    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """The input fails to satisfy the constraints specified by an Amazon Web Services service."""


class ValidationExceptionErrorAwsCostExplorerServiceOperationsApiDict(TypedDict):
    message: str
    reason: ReasonOtherOrStr
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
