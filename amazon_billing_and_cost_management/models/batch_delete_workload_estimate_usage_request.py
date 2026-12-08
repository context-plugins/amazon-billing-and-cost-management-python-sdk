from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchDeleteWorkloadEstimateUsageRequest(SdkBaseModel):
    workload_estimate_id: str = Field(alias="workloadEstimateId")
    """The ID of the Workload estimate for which you want to delete the modeled usage."""

    ids: list[str]
    """List of usage that you want to delete from the Workload estimate."""


class BatchDeleteWorkloadEstimateUsageRequestDict(TypedDict):
    workload_estimate_id: str
    ids: list[str]
