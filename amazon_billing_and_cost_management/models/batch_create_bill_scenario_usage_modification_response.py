from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_create_bill_scenario_usage_modification_error import (
    BatchCreateBillScenarioUsageModificationError,
    BatchCreateBillScenarioUsageModificationErrorDict,
)
from .batch_create_bill_scenario_usage_modification_item import (
    BatchCreateBillScenarioUsageModificationItem,
    BatchCreateBillScenarioUsageModificationItemDict,
)


class BatchCreateBillScenarioUsageModificationResponse(SdkBaseModel):
    items: Optional[list[BatchCreateBillScenarioUsageModificationItem]] = UNSET
    """Returns the list of successful usage line items that were created for the Bill Scenario."""

    errors: Optional[list[BatchCreateBillScenarioUsageModificationError]] = UNSET
    """Returns the list of errors reason and the usage item keys that cannot be created in the Bill Scenario."""


class BatchCreateBillScenarioUsageModificationResponseDict(TypedDict):
    items: NotRequired[list[BatchCreateBillScenarioUsageModificationItemDict]]
    errors: NotRequired[list[BatchCreateBillScenarioUsageModificationErrorDict]]
