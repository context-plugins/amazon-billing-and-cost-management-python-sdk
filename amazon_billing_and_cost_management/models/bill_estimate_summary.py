from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bill_interval import BillInterval, BillIntervalDict
from .enums.status_aws_cost_explorer_service_bill_estimate_api import StatusAwsCostExplorerServiceBillEstimateApiOrStr


class BillEstimateSummary(SdkBaseModel):
    id: str
    """The unique identifier of the bill estimate."""

    name: Optional[str] = UNSET
    """The name of the bill estimate."""

    status: Optional[StatusAwsCostExplorerServiceBillEstimateApiOrStr] = UNSET
    """The current status of the bill estimate."""

    bill_interval: Optional[BillInterval] = Field(default=UNSET, alias="billInterval")
    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the bill estimate was created."""

    expires_at: Optional[str] = Field(default=UNSET, alias="expiresAt")
    """The timestamp when the bill estimate will expire."""


class BillEstimateSummaryDict(TypedDict):
    id: str
    name: NotRequired[str]
    status: NotRequired[StatusAwsCostExplorerServiceBillEstimateApiOrStr]
    bill_interval: NotRequired[BillIntervalDict]
    created_at: NotRequired[str]
    expires_at: NotRequired[str]
