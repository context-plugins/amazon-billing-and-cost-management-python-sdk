from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code_variant_jgylws import ErrorCodeVariantJgylwsOrStr


class BatchDeleteWorkloadEstimateUsageError(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the error."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The message that describes the error."""

    error_code: Optional[ErrorCodeVariantJgylwsOrStr] = Field(default=UNSET, alias="errorCode")
    """The code associated with the error."""


class BatchDeleteWorkloadEstimateUsageErrorDict(TypedDict):
    id: NotRequired[str]
    error_message: NotRequired[str]
    error_code: NotRequired[ErrorCodeVariantJgylwsOrStr]
