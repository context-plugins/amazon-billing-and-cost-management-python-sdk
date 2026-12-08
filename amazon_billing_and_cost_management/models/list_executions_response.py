from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .execution_reference import ExecutionReference, ExecutionReferenceDict


class ListExecutionsResponse(SdkBaseModel):
    executions: Optional[list[ExecutionReference]] = Field(default=UNSET, alias="Executions")
    """The list of executions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results."""


class ListExecutionsResponseDict(TypedDict):
    executions: NotRequired[list[ExecutionReferenceDict]]
    next_token: NotRequired[str]
