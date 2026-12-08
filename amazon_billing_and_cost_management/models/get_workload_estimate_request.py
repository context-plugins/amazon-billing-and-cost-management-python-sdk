from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetWorkloadEstimateRequest(SdkBaseModel):
    identifier: str
    """The unique identifier of the workload estimate to retrieve."""


class GetWorkloadEstimateRequestDict(TypedDict):
    identifier: str
