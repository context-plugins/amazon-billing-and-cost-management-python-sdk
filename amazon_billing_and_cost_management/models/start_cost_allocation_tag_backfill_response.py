from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cost_allocation_tag_backfill_request import CostAllocationTagBackfillRequest, CostAllocationTagBackfillRequestDict


class StartCostAllocationTagBackfillResponse(SdkBaseModel):
    backfill_request: Optional[CostAllocationTagBackfillRequest] = Field(default=UNSET, alias="BackfillRequest")


class StartCostAllocationTagBackfillResponseDict(TypedDict):
    backfill_request: NotRequired[CostAllocationTagBackfillRequestDict]
