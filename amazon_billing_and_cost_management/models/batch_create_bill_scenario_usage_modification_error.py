from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code_aws_cost_explorer_service_bill_scenario_usage_modification_api import (
    ErrorCodeAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr,
)


class BatchCreateBillScenarioUsageModificationError(SdkBaseModel):
    key: Optional[str] = UNSET
    """The key of the entry that caused the error."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """A descriptive message for the error that occurred."""

    error_code: Optional[ErrorCodeAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr] = Field(
        default=UNSET, alias="errorCode"
    )
    """The error code associated with the failed operation."""


class BatchCreateBillScenarioUsageModificationErrorDict(TypedDict):
    key: NotRequired[str]
    error_message: NotRequired[str]
    error_code: NotRequired[ErrorCodeAwsCostExplorerServiceBillScenarioUsageModificationApiOrStr]
