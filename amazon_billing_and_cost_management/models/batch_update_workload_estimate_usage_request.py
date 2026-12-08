from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_update_workload_estimate_usage_entry import (
    BatchUpdateWorkloadEstimateUsageEntry,
    BatchUpdateWorkloadEstimateUsageEntryDict,
)


class BatchUpdateWorkloadEstimateUsageRequest(SdkBaseModel):
    workload_estimate_id: str = Field(alias="workloadEstimateId")
    """The ID of the Workload estimate for which you want to modify the usage lines."""

    usage: list[BatchUpdateWorkloadEstimateUsageEntry]
    """List of usage line amounts and usage group that you want to update in a Workload estimate identified by the usage
    ID."""


class BatchUpdateWorkloadEstimateUsageRequestDict(TypedDict):
    workload_estimate_id: str
    usage: list[BatchUpdateWorkloadEstimateUsageEntryDict]
