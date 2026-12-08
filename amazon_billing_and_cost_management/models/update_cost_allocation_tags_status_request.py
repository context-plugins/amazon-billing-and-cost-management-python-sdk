from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .cost_allocation_tag_status_entry import CostAllocationTagStatusEntry, CostAllocationTagStatusEntryDict


class UpdateCostAllocationTagsStatusRequest(SdkBaseModel):
    cost_allocation_tags_status: list[CostAllocationTagStatusEntry] = Field(alias="CostAllocationTagsStatus")
    """The list of CostAllocationTagStatusEntry objects that are used to update cost allocation tags status for this
    request."""


class UpdateCostAllocationTagsStatusRequestDict(TypedDict):
    cost_allocation_tags_status: list[CostAllocationTagStatusEntryDict]
