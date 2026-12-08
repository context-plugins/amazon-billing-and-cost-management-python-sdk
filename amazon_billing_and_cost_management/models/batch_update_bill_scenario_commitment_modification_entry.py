from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchUpdateBillScenarioCommitmentModificationEntry(SdkBaseModel):
    id: str
    """The unique identifier of the commitment modification to update."""

    group: Optional[str] = UNSET
    """The updated group identifier for the commitment modification."""


class BatchUpdateBillScenarioCommitmentModificationEntryDict(TypedDict):
    id: str
    group: NotRequired[str]
