from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_scenario_commitment_modification_action import (
    BillScenarioCommitmentModificationAction,
    BillScenarioCommitmentModificationActionDict,
)


class BatchCreateBillScenarioCommitmentModificationItem(SdkBaseModel):
    key: Optional[str] = UNSET
    """The key of the successfully created entry. This can be any valid string. This key is useful to identify errors
    associated with any commitment entry as any error is returned with this key."""

    id: Optional[str] = UNSET
    """The unique identifier assigned to the created commitment modification."""

    group: Optional[str] = UNSET
    """The group identifier for the created commitment modification."""

    usage_account_id: Optional[str] = Field(default=UNSET, alias="usageAccountId")
    """The Amazon Web Services account ID associated with the created commitment modification."""

    commitment_action: Optional[BillScenarioCommitmentModificationAction] = Field(
        default=UNSET, alias="commitmentAction"
    )
    """Exactly one member is set."""


class BatchCreateBillScenarioCommitmentModificationItemDict(TypedDict):
    key: NotRequired[str]
    id: NotRequired[str]
    group: NotRequired[str]
    usage_account_id: NotRequired[str]
    commitment_action: NotRequired[BillScenarioCommitmentModificationActionDict]
