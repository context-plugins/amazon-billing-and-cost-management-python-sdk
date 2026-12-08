from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteBillEstimateRequest(SdkBaseModel):
    identifier: str
    """The unique identifier of the bill estimate to delete."""


class DeleteBillEstimateRequestDict(TypedDict):
    identifier: str
