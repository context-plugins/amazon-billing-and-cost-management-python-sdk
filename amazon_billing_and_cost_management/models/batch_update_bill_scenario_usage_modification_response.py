from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_update_bill_scenario_usage_modification_error import (
    BatchUpdateBillScenarioUsageModificationError,
    BatchUpdateBillScenarioUsageModificationErrorDict,
)
from .bill_scenario_usage_modification_item import (
    BillScenarioUsageModificationItem,
    BillScenarioUsageModificationItemDict,
)


class BatchUpdateBillScenarioUsageModificationResponse(SdkBaseModel):
    items: Optional[list[BillScenarioUsageModificationItem]] = UNSET
    """Returns the list of successful usage line items that were updated for a Bill Scenario."""

    errors: Optional[list[BatchUpdateBillScenarioUsageModificationError]] = UNSET
    """Returns the list of error reasons and usage line item IDs that could not be updated for the Bill Scenario."""


class BatchUpdateBillScenarioUsageModificationResponseDict(TypedDict):
    items: NotRequired[list[BillScenarioUsageModificationItemDict]]
    errors: NotRequired[list[BatchUpdateBillScenarioUsageModificationErrorDict]]
