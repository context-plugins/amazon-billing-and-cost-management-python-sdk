from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartCostAllocationTagBackfillRequest(SdkBaseModel):
    backfill_from: str = Field(alias="BackfillFrom")
    """The date you want the backfill to start from. The date can only be a first day of the month (a billing start
    date). Dates can't precede the previous twelve months, or in the future."""


class StartCostAllocationTagBackfillRequestDict(TypedDict):
    backfill_from: str
