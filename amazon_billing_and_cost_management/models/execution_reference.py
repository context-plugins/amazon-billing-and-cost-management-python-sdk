from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .execution_status import ExecutionStatus, ExecutionStatusDict


class ExecutionReference(SdkBaseModel):
    execution_id: str = Field(alias="ExecutionId")
    """The ID for this specific execution."""

    execution_status: ExecutionStatus = Field(alias="ExecutionStatus")


class ExecutionReferenceDict(TypedDict):
    execution_id: str
    execution_status: ExecutionStatusDict
