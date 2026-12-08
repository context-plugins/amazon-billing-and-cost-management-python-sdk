from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_update_bill_scenario_commitment_modification_entry import (
    BatchUpdateBillScenarioCommitmentModificationEntry,
    BatchUpdateBillScenarioCommitmentModificationEntryDict,
)


class BatchUpdateBillScenarioCommitmentModificationRequest(SdkBaseModel):
    bill_scenario_id: str = Field(alias="billScenarioId")
    """The ID of the Bill Scenario for which you want to modify the commitment group of a modeled commitment."""

    commitment_modifications: list[BatchUpdateBillScenarioCommitmentModificationEntry] = Field(
        alias="commitmentModifications"
    )
    """List of commitments that you want to update in a Bill Scenario."""


class BatchUpdateBillScenarioCommitmentModificationRequestDict(TypedDict):
    bill_scenario_id: str
    commitment_modifications: list[BatchUpdateBillScenarioCommitmentModificationEntryDict]
