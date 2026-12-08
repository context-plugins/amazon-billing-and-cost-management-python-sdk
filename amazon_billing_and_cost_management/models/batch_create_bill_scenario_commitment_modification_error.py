from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code import ErrorCodeOrStr


class BatchCreateBillScenarioCommitmentModificationError(SdkBaseModel):
    key: Optional[str] = UNSET
    """The key of the entry that caused the error."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """A descriptive message for the error that occurred."""

    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="errorCode")
    """The error code associated with the failed operation."""


class BatchCreateBillScenarioCommitmentModificationErrorDict(TypedDict):
    key: NotRequired[str]
    error_message: NotRequired[str]
    error_code: NotRequired[ErrorCodeOrStr]
