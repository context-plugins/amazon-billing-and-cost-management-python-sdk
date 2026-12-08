from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteWorkloadEstimateRequest(SdkBaseModel):
    identifier: str
    """The unique identifier of the workload estimate to delete."""


class DeleteWorkloadEstimateRequestDict(TypedDict):
    identifier: str
