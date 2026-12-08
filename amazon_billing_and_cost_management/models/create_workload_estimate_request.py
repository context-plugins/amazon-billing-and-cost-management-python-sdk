from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rate_type import RateTypeOrStr


class CreateWorkloadEstimateRequest(SdkBaseModel):
    name: str
    """A descriptive name for the workload estimate."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request."""

    rate_type: Optional[RateTypeOrStr] = Field(default=UNSET, alias="rateType")
    """The type of pricing rates to use for the estimate."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags to apply to the workload estimate."""


class CreateWorkloadEstimateRequestDict(TypedDict):
    name: str
    client_token: NotRequired[str]
    rate_type: NotRequired[RateTypeOrStr]
    tags: NotRequired[dict[str, str]]
