from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code_aws_cost_explorer_service_operations_api import (
    StatusCodeAwsCostExplorerServiceOperationsApiOrStr,
)
from .enums.status_reason_aws_cost_explorer_service_operations_api import (
    StatusReasonAwsCostExplorerServiceOperationsApiOrStr,
)


class ExecutionStatus(SdkBaseModel):
    status_code: Optional[StatusCodeAwsCostExplorerServiceOperationsApiOrStr] = Field(default=UNSET, alias="StatusCode")
    """The code for the status of the execution."""

    status_reason: Optional[StatusReasonAwsCostExplorerServiceOperationsApiOrStr] = Field(
        default=UNSET, alias="StatusReason"
    )
    """The reason for the failed status."""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """The time when the execution was created."""

    completed_at: Optional[str] = Field(default=UNSET, alias="CompletedAt")
    """The time when the execution was completed."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="LastUpdatedAt")
    """The time when the execution was last updated."""


class ExecutionStatusDict(TypedDict):
    status_code: NotRequired[StatusCodeAwsCostExplorerServiceOperationsApiOrStr]
    status_reason: NotRequired[StatusReasonAwsCostExplorerServiceOperationsApiOrStr]
    created_at: NotRequired[str]
    completed_at: NotRequired[str]
    last_updated_at: NotRequired[str]
