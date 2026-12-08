from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_cost_allocation_tags_status_error import (
    UpdateCostAllocationTagsStatusError,
    UpdateCostAllocationTagsStatusErrorDict,
)


class UpdateCostAllocationTagsStatusResponse(SdkBaseModel):
    errors: Optional[list[UpdateCostAllocationTagsStatusError]] = Field(default=UNSET, alias="Errors")
    """A list of UpdateCostAllocationTagsStatusError objects with error details about each cost allocation tag that
    can't be updated. If there's no failure, an empty array returns."""


class UpdateCostAllocationTagsStatusResponseDict(TypedDict):
    errors: NotRequired[list[UpdateCostAllocationTagsStatusErrorDict]]
