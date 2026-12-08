from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExecuteScheduledReportRequest(SdkBaseModel):
    arn: str
    """The ARN of the scheduled report to execute."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="dryRun")
    """When set to true, validates the scheduled report configuration without triggering an actual execution."""


class ExecuteScheduledReportRequestDict(TypedDict):
    arn: str
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
