from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_update_bill_scenario_commitment_modification_error import (
    BatchUpdateBillScenarioCommitmentModificationError,
    BatchUpdateBillScenarioCommitmentModificationErrorDict,
)
from .bill_scenario_commitment_modification_item import (
    BillScenarioCommitmentModificationItem,
    BillScenarioCommitmentModificationItemDict,
)


class BatchUpdateBillScenarioCommitmentModificationResponse(SdkBaseModel):
    items: Optional[list[BillScenarioCommitmentModificationItem]] = UNSET
    """Returns the list of successful commitment line items that were updated for a Bill Scenario."""

    errors: Optional[list[BatchUpdateBillScenarioCommitmentModificationError]] = UNSET
    """Returns the list of error reasons and commitment line item IDs that could not be updated for the Bill
    Scenario."""


class BatchUpdateBillScenarioCommitmentModificationResponseDict(TypedDict):
    items: NotRequired[list[BillScenarioCommitmentModificationItemDict]]
    errors: NotRequired[list[BatchUpdateBillScenarioCommitmentModificationErrorDict]]
