from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetExecutionRequest(SdkBaseModel):
    export_arn: str = Field(alias="ExportArn")
    """The Amazon Resource Name (ARN) of the Export object that generated this specific execution."""

    execution_id: str = Field(alias="ExecutionId")
    """The ID for this specific execution."""


class GetExecutionRequestDict(TypedDict):
    export_arn: str
    execution_id: str
