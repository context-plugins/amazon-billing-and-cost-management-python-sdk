from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_recommended_actions_validation_exception_field import (
    BcmRecommendedActionsValidationExceptionField,
    BcmRecommendedActionsValidationExceptionFieldDict,
)
from .enums.reason_cannot_parse import ReasonCannotParseOrStr


class BcmRecommendedActionsValidationExceptionError(SdkBaseModel):
    message: str
    reason: ReasonCannotParseOrStr
    """Provides a single, overarching explanation for the validation failure."""

    field_list: Optional[list[BcmRecommendedActionsValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """Lists each problematic field and why it failed validation."""


class BcmRecommendedActionsValidationExceptionErrorDict(TypedDict):
    message: str
    reason: ReasonCannotParseOrStr
    field_list: NotRequired[list[BcmRecommendedActionsValidationExceptionFieldDict]]
