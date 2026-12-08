from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usage_amount import UsageAmount, UsageAmountDict


class BatchUpdateBillScenarioUsageModificationEntry(SdkBaseModel):
    id: str
    """The unique identifier of the usage modification to update."""

    group: Optional[str] = UNSET
    """The updated group identifier for the usage modification."""

    amounts: Optional[list[UsageAmount]] = UNSET
    """The updated usage amounts for the modification."""


class BatchUpdateBillScenarioUsageModificationEntryDict(TypedDict):
    id: str
    group: NotRequired[str]
    amounts: NotRequired[list[UsageAmountDict]]
