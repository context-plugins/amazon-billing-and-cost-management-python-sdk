from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_create_workload_estimate_usage_entry import (
    BatchCreateWorkloadEstimateUsageEntry,
    BatchCreateWorkloadEstimateUsageEntryDict,
)


class BatchCreateWorkloadEstimateUsageRequest(SdkBaseModel):
    workload_estimate_id: str = Field(alias="workloadEstimateId")
    """The ID of the Workload estimate for which you want to create the modeled usage."""

    usage: list[BatchCreateWorkloadEstimateUsageEntry]
    """List of usage that you want to model in the Workload estimate."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class BatchCreateWorkloadEstimateUsageRequestDict(TypedDict):
    workload_estimate_id: str
    usage: list[BatchCreateWorkloadEstimateUsageEntryDict]
    client_token: NotRequired[str]
