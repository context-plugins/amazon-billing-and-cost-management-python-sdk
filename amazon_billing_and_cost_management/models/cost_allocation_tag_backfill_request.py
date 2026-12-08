from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.backfill_status import BackfillStatusOrStr


class CostAllocationTagBackfillRequest(SdkBaseModel):
    backfill_from: Optional[str] = Field(default=UNSET, alias="BackfillFrom")
    """The date the backfill starts from."""

    requested_at: Optional[str] = Field(default=UNSET, alias="RequestedAt")
    """The time when the backfill was requested."""

    completed_at: Optional[str] = Field(default=UNSET, alias="CompletedAt")
    """The backfill completion time."""

    backfill_status: Optional[BackfillStatusOrStr] = Field(default=UNSET, alias="BackfillStatus")
    """The status of the cost allocation tag backfill request."""

    last_updated_at: Optional[str] = Field(default=UNSET, alias="LastUpdatedAt")
    """The time when the backfill status was last updated."""


class CostAllocationTagBackfillRequestDict(TypedDict):
    backfill_from: NotRequired[str]
    requested_at: NotRequired[str]
    completed_at: NotRequired[str]
    backfill_status: NotRequired[BackfillStatusOrStr]
    last_updated_at: NotRequired[str]
