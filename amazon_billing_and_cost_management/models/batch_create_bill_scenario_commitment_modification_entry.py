from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_scenario_commitment_modification_action import (
    BillScenarioCommitmentModificationAction,
    BillScenarioCommitmentModificationActionDict,
)


class BatchCreateBillScenarioCommitmentModificationEntry(SdkBaseModel):
    key: str
    """A unique identifier for this entry in the batch operation. This can be any valid string. This key is useful to
    identify errors associated with any commitment entry as any error is returned with this key."""

    group: Optional[str] = UNSET
    """An optional group identifier for the commitment modification."""

    usage_account_id: str = Field(alias="usageAccountId")
    """The Amazon Web Services account ID to which this commitment will be applied to."""

    commitment_action: BillScenarioCommitmentModificationAction = Field(alias="commitmentAction")
    """Exactly one member is set."""


class BatchCreateBillScenarioCommitmentModificationEntryDict(TypedDict):
    key: str
    group: NotRequired[str]
    usage_account_id: str
    commitment_action: BillScenarioCommitmentModificationActionDict
