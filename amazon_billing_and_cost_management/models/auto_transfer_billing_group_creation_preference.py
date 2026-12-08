from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutoTransferBillingGroupCreationPreference(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Specifies whether Billing Conductor automatically creates billing groups for the billing transfer. The preference
    is disabled by default."""

    pricing_plan_arn: Optional[str] = Field(default=UNSET, alias="PricingPlanArn")
    """The Amazon Resource Name (ARN) of the pricing plan to apply to the automatically created billing groups. This
    value is required when Enabled is true, and must be omitted when Enabled is false."""


class AutoTransferBillingGroupCreationPreferenceDict(TypedDict):
    enabled: bool
    pricing_plan_arn: NotRequired[str]
