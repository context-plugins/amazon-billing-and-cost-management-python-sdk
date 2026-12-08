from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: str
    reason: ReasonOrStr
    """The input fails to satisfy the constraints specified by an Amazon Web Services service."""

    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """The input fails to satisfy the constraints specified by an Amazon Web Services service."""


class ValidationExceptionErrorDict(TypedDict):
    message: str
    reason: ReasonOrStr
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
