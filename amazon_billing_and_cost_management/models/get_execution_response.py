from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .execution_status import ExecutionStatus, ExecutionStatusDict
from .export import Export, ExportDict


class GetExecutionResponse(SdkBaseModel):
    execution_id: Optional[str] = Field(default=UNSET, alias="ExecutionId")
    """The ID for this specific execution."""

    export: Optional[Export] = Field(default=UNSET, alias="Export")
    execution_status: Optional[ExecutionStatus] = Field(default=UNSET, alias="ExecutionStatus")


class GetExecutionResponseDict(TypedDict):
    execution_id: NotRequired[str]
    export: NotRequired[ExportDict]
    execution_status: NotRequired[ExecutionStatusDict]
