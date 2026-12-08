from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.cost_currency_update_workload_estimate_response import CostCurrencyUpdateWorkloadEstimateResponseOrStr
from .enums.rate_type_update_workload_estimate_response import RateTypeUpdateWorkloadEstimateResponseOrStr
from .enums.status_update_workload_estimate_response import StatusUpdateWorkloadEstimateResponseOrStr


class UpdateWorkloadEstimateResponse(SdkBaseModel):
    id: str
    """The unique identifier of the updated workload estimate."""

    name: Optional[str] = UNSET
    """The updated name of the workload estimate."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the workload estimate was originally created."""

    expires_at: Optional[str] = Field(default=UNSET, alias="expiresAt")
    """The updated expiration timestamp for the workload estimate."""

    rate_type: Optional[RateTypeUpdateWorkloadEstimateResponseOrStr] = Field(default=UNSET, alias="rateType")
    """The type of pricing rates used for the updated estimate."""

    rate_timestamp: Optional[str] = Field(default=UNSET, alias="rateTimestamp")
    """The timestamp of the pricing rates used for the updated estimate."""

    status: Optional[StatusUpdateWorkloadEstimateResponseOrStr] = UNSET
    """The current status of the updated workload estimate."""

    total_cost: Optional[float] = Field(default=UNSET, alias="totalCost")
    """The updated total estimated cost for the workload."""

    cost_currency: Optional[CostCurrencyUpdateWorkloadEstimateResponseOrStr] = Field(
        default=UNSET, alias="costCurrency"
    )
    """The currency of the updated estimated cost."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """An error message if the workload estimate update failed."""


class UpdateWorkloadEstimateResponseDict(TypedDict):
    id: str
    name: NotRequired[str]
    created_at: NotRequired[str]
    expires_at: NotRequired[str]
    rate_type: NotRequired[RateTypeUpdateWorkloadEstimateResponseOrStr]
    rate_timestamp: NotRequired[str]
    status: NotRequired[StatusUpdateWorkloadEstimateResponseOrStr]
    total_cost: NotRequired[float]
    cost_currency: NotRequired[CostCurrencyUpdateWorkloadEstimateResponseOrStr]
    failure_message: NotRequired[str]
