from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_field_validation_failed import ReasonFieldValidationFailedOrStr
from .validation_exception_detail import ValidationExceptionDetail, ValidationExceptionDetailDict


class CostOptimizationHubValidationExceptionError(SdkBaseModel):
    message: str
    reason: Optional[ReasonFieldValidationFailedOrStr] = UNSET
    """The reason for the validation exception."""

    fields: Optional[list[ValidationExceptionDetail]] = UNSET
    """The list of fields that are invalid."""


class CostOptimizationHubValidationExceptionErrorDict(TypedDict):
    message: str
    reason: NotRequired[ReasonFieldValidationFailedOrStr]
    fields: NotRequired[list[ValidationExceptionDetailDict]]
