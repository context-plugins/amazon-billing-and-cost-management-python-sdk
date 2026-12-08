from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_delete_bill_scenario_usage_modification_error import (
    BatchDeleteBillScenarioUsageModificationError,
    BatchDeleteBillScenarioUsageModificationErrorDict,
)


class BatchDeleteBillScenarioUsageModificationResponse(SdkBaseModel):
    errors: Optional[list[BatchDeleteBillScenarioUsageModificationError]] = UNSET
    """Returns the list of errors reason and the usage item keys that cannot be deleted from the Bill Scenario."""


class BatchDeleteBillScenarioUsageModificationResponseDict(TypedDict):
    errors: NotRequired[list[BatchDeleteBillScenarioUsageModificationErrorDict]]
