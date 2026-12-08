from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_create_bill_scenario_commitment_modification_entry import (
    BatchCreateBillScenarioCommitmentModificationEntry,
    BatchCreateBillScenarioCommitmentModificationEntryDict,
)


class BatchCreateBillScenarioCommitmentModificationRequest(SdkBaseModel):
    bill_scenario_id: str = Field(alias="billScenarioId")
    """The ID of the Bill Scenario for which you want to create the modeled commitment."""

    commitment_modifications: list[BatchCreateBillScenarioCommitmentModificationEntry] = Field(
        alias="commitmentModifications"
    )
    """List of commitments that you want to model in the Bill Scenario."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class BatchCreateBillScenarioCommitmentModificationRequestDict(TypedDict):
    bill_scenario_id: str
    commitment_modifications: list[BatchCreateBillScenarioCommitmentModificationEntryDict]
    client_token: NotRequired[str]
