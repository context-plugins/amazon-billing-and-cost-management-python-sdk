from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.cost_currency import CostCurrencyOrStr
from .enums.rate_type_variant_exqome import RateTypeVariantExqomeOrStr
from .enums.status_aws_cost_explorer_service_workload_estimate_api import (
    StatusAwsCostExplorerServiceWorkloadEstimateApiOrStr,
)


class CreateWorkloadEstimateResponse(SdkBaseModel):
    id: str
    """The unique identifier for the created workload estimate."""

    name: Optional[str] = UNSET
    """The name of the created workload estimate."""

    created_at: Optional[str] = Field(default=UNSET, alias="createdAt")
    """The timestamp when the workload estimate was created."""

    expires_at: Optional[str] = Field(default=UNSET, alias="expiresAt")
    """The timestamp when the workload estimate will expire."""

    rate_type: Optional[RateTypeVariantExqomeOrStr] = Field(default=UNSET, alias="rateType")
    """The type of pricing rates used for the estimate."""

    rate_timestamp: Optional[str] = Field(default=UNSET, alias="rateTimestamp")
    """The timestamp of the pricing rates used for the estimate."""

    status: Optional[StatusAwsCostExplorerServiceWorkloadEstimateApiOrStr] = UNSET
    """The current status of the workload estimate."""

    total_cost: Optional[float] = Field(default=UNSET, alias="totalCost")
    """The total estimated cost for the workload."""

    cost_currency: Optional[CostCurrencyOrStr] = Field(default=UNSET, alias="costCurrency")
    """The currency of the estimated cost."""

    failure_message: Optional[str] = Field(default=UNSET, alias="failureMessage")
    """An error message if the workload estimate creation failed."""


class CreateWorkloadEstimateResponseDict(TypedDict):
    id: str
    name: NotRequired[str]
    created_at: NotRequired[str]
    expires_at: NotRequired[str]
    rate_type: NotRequired[RateTypeVariantExqomeOrStr]
    rate_timestamp: NotRequired[str]
    status: NotRequired[StatusAwsCostExplorerServiceWorkloadEstimateApiOrStr]
    total_cost: NotRequired[float]
    cost_currency: NotRequired[CostCurrencyOrStr]
    failure_message: NotRequired[str]
