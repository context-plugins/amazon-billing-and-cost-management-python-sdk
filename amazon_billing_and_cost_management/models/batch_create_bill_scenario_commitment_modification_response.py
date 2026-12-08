from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_create_bill_scenario_commitment_modification_error import (
    BatchCreateBillScenarioCommitmentModificationError,
    BatchCreateBillScenarioCommitmentModificationErrorDict,
)
from .batch_create_bill_scenario_commitment_modification_item import (
    BatchCreateBillScenarioCommitmentModificationItem,
    BatchCreateBillScenarioCommitmentModificationItemDict,
)


class BatchCreateBillScenarioCommitmentModificationResponse(SdkBaseModel):
    items: Optional[list[BatchCreateBillScenarioCommitmentModificationItem]] = UNSET
    """Returns the list of successful commitment line items that were created for the Bill Scenario."""

    errors: Optional[list[BatchCreateBillScenarioCommitmentModificationError]] = UNSET
    """Returns the list of errors reason and the commitment item keys that cannot be created in the Bill Scenario."""


class BatchCreateBillScenarioCommitmentModificationResponseDict(TypedDict):
    items: NotRequired[list[BatchCreateBillScenarioCommitmentModificationItemDict]]
    errors: NotRequired[list[BatchCreateBillScenarioCommitmentModificationErrorDict]]
