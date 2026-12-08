from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code_batch_update_bill_scenario_commitment_modification_error import (
    ErrorCodeBatchUpdateBillScenarioCommitmentModificationErrorOrStr,
)


class BatchUpdateBillScenarioCommitmentModificationError(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the error."""

    error_code: Optional[ErrorCodeBatchUpdateBillScenarioCommitmentModificationErrorOrStr] = Field(
        default=UNSET, alias="errorCode"
    )
    """The code associated with the error."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The message that describes the error."""


class BatchUpdateBillScenarioCommitmentModificationErrorDict(TypedDict):
    id: NotRequired[str]
    error_code: NotRequired[ErrorCodeBatchUpdateBillScenarioCommitmentModificationErrorOrStr]
    error_message: NotRequired[str]
