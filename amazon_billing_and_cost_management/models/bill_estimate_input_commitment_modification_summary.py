from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_scenario_commitment_modification_action import (
    BillScenarioCommitmentModificationAction,
    BillScenarioCommitmentModificationActionDict,
)


class BillEstimateInputCommitmentModificationSummary(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier of the commitment modification."""

    group: Optional[str] = UNSET
    """The group identifier for the commitment modification."""

    usage_account_id: Optional[str] = Field(default=UNSET, alias="usageAccountId")
    """The Amazon Web Services account ID associated with this commitment modification."""

    commitment_action: Optional[BillScenarioCommitmentModificationAction] = Field(
        default=UNSET, alias="commitmentAction"
    )
    """Exactly one member is set."""


class BillEstimateInputCommitmentModificationSummaryDict(TypedDict):
    id: NotRequired[str]
    group: NotRequired[str]
    usage_account_id: NotRequired[str]
    commitment_action: NotRequired[BillScenarioCommitmentModificationActionDict]
