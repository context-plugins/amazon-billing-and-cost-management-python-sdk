from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .root_cause_impact import RootCauseImpact, RootCauseImpactDict


class RootCause(SdkBaseModel):
    service: Optional[str] = Field(default=UNSET, alias="Service")
    """The Amazon Web Services service name that's associated with the cost anomaly."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Amazon Web Services Region that's associated with the cost anomaly."""

    linked_account: Optional[str] = Field(default=UNSET, alias="LinkedAccount")
    """The member account value that's associated with the cost anomaly."""

    linked_account_name: Optional[str] = Field(default=UNSET, alias="LinkedAccountName")
    """The member account name value that's associated with the cost anomaly."""

    usage_type: Optional[str] = Field(default=UNSET, alias="UsageType")
    """The UsageType value that's associated with the cost anomaly."""

    impact: Optional[RootCauseImpact] = Field(default=UNSET, alias="Impact")


class RootCauseDict(TypedDict):
    service: NotRequired[str]
    region: NotRequired[str]
    linked_account: NotRequired[str]
    linked_account_name: NotRequired[str]
    usage_type: NotRequired[str]
    impact: NotRequired[RootCauseImpactDict]
