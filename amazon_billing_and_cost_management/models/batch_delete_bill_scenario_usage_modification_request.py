from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchDeleteBillScenarioUsageModificationRequest(SdkBaseModel):
    bill_scenario_id: str = Field(alias="billScenarioId")
    """The ID of the Bill Scenario for which you want to delete the modeled usage."""

    ids: list[str]
    """List of usage that you want to delete from the Bill Scenario."""


class BatchDeleteBillScenarioUsageModificationRequestDict(TypedDict):
    bill_scenario_id: str
    ids: list[str]
