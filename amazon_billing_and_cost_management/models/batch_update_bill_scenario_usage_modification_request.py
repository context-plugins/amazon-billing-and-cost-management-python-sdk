from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_update_bill_scenario_usage_modification_entry import (
    BatchUpdateBillScenarioUsageModificationEntry,
    BatchUpdateBillScenarioUsageModificationEntryDict,
)


class BatchUpdateBillScenarioUsageModificationRequest(SdkBaseModel):
    bill_scenario_id: str = Field(alias="billScenarioId")
    """The ID of the Bill Scenario for which you want to modify the usage lines."""

    usage_modifications: list[BatchUpdateBillScenarioUsageModificationEntry] = Field(alias="usageModifications")
    """List of usage lines that you want to update in a Bill Scenario identified by the usage ID."""


class BatchUpdateBillScenarioUsageModificationRequestDict(TypedDict):
    bill_scenario_id: str
    usage_modifications: list[BatchUpdateBillScenarioUsageModificationEntryDict]
