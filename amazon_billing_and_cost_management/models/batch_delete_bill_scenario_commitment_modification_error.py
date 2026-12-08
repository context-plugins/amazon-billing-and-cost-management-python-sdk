from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code_batch_delete_bill_scenario_commitment_modification_error import (
    ErrorCodeBatchDeleteBillScenarioCommitmentModificationErrorOrStr,
)


class BatchDeleteBillScenarioCommitmentModificationError(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the error."""

    error_code: Optional[ErrorCodeBatchDeleteBillScenarioCommitmentModificationErrorOrStr] = Field(
        default=UNSET, alias="errorCode"
    )
    """The code associated with the error."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The message that describes the error."""


class BatchDeleteBillScenarioCommitmentModificationErrorDict(TypedDict):
    id: NotRequired[str]
    error_code: NotRequired[ErrorCodeBatchDeleteBillScenarioCommitmentModificationErrorOrStr]
    error_message: NotRequired[str]
