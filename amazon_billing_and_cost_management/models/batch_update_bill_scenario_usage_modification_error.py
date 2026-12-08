from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code_batch_update_bill_scenario_usage_modification_error import (
    ErrorCodeBatchUpdateBillScenarioUsageModificationErrorOrStr,
)


class BatchUpdateBillScenarioUsageModificationError(SdkBaseModel):
    id: Optional[str] = UNSET
    """The ID of the error."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The message that describes the error."""

    error_code: Optional[ErrorCodeBatchUpdateBillScenarioUsageModificationErrorOrStr] = Field(
        default=UNSET, alias="errorCode"
    )
    """The code associated with the error."""


class BatchUpdateBillScenarioUsageModificationErrorDict(TypedDict):
    id: NotRequired[str]
    error_message: NotRequired[str]
    error_code: NotRequired[ErrorCodeBatchUpdateBillScenarioUsageModificationErrorOrStr]
