from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_create_bill_scenario_usage_modification_entry import (
    BatchCreateBillScenarioUsageModificationEntry,
    BatchCreateBillScenarioUsageModificationEntryDict,
)


class BatchCreateBillScenarioUsageModificationRequest(SdkBaseModel):
    bill_scenario_id: str = Field(alias="billScenarioId")
    """The ID of the Bill Scenario for which you want to create the modeled usage."""

    usage_modifications: list[BatchCreateBillScenarioUsageModificationEntry] = Field(alias="usageModifications")
    """List of usage that you want to model in the Bill Scenario."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class BatchCreateBillScenarioUsageModificationRequestDict(TypedDict):
    bill_scenario_id: str
    usage_modifications: list[BatchCreateBillScenarioUsageModificationEntryDict]
    client_token: NotRequired[str]
