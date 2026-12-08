from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchDeleteBillScenarioCommitmentModificationRequest(SdkBaseModel):
    bill_scenario_id: str = Field(alias="billScenarioId")
    """The ID of the Bill Scenario for which you want to delete the modeled commitment."""

    ids: list[str]
    """List of commitments that you want to delete from the Bill Scenario."""


class BatchDeleteBillScenarioCommitmentModificationRequestDict(TypedDict):
    bill_scenario_id: str
    ids: list[str]
