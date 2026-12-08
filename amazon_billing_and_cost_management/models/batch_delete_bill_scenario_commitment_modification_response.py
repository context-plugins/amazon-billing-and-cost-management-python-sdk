from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_delete_bill_scenario_commitment_modification_error import (
    BatchDeleteBillScenarioCommitmentModificationError,
    BatchDeleteBillScenarioCommitmentModificationErrorDict,
)


class BatchDeleteBillScenarioCommitmentModificationResponse(SdkBaseModel):
    errors: Optional[list[BatchDeleteBillScenarioCommitmentModificationError]] = UNSET
    """Returns the list of errors reason and the commitment item keys that cannot be deleted from the Bill Scenario."""


class BatchDeleteBillScenarioCommitmentModificationResponseDict(TypedDict):
    errors: NotRequired[list[BatchDeleteBillScenarioCommitmentModificationErrorDict]]
