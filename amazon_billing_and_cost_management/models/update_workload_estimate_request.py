from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateWorkloadEstimateRequest(SdkBaseModel):
    identifier: str
    """The unique identifier of the workload estimate to update."""

    name: Optional[str] = UNSET
    """The new name for the workload estimate."""

    expires_at: Optional[str] = Field(default=UNSET, alias="expiresAt")
    """The new expiration date for the workload estimate."""


class UpdateWorkloadEstimateRequestDict(TypedDict):
    identifier: str
    name: NotRequired[str]
    expires_at: NotRequired[str]
