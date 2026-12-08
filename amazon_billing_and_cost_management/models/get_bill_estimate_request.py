from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetBillEstimateRequest(SdkBaseModel):
    identifier: str
    """The unique identifier of the bill estimate to retrieve."""


class GetBillEstimateRequestDict(TypedDict):
    identifier: str
