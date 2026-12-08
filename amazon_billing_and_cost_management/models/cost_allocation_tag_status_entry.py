from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_cost_allocation_tag_status_entry import StatusCostAllocationTagStatusEntryOrStr


class CostAllocationTagStatusEntry(SdkBaseModel):
    tag_key: str = Field(alias="TagKey")
    """The key for the cost allocation tag."""

    status: StatusCostAllocationTagStatusEntryOrStr = Field(alias="Status")
    """The status of a cost allocation tag."""


class CostAllocationTagStatusEntryDict(TypedDict):
    tag_key: str
    status: StatusCostAllocationTagStatusEntryOrStr
