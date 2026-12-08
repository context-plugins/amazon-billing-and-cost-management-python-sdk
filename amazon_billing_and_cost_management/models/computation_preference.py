from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ComputationPreference(SdkBaseModel):
    pricing_plan_arn: str = Field(alias="PricingPlanArn")
    """The Amazon Resource Name (ARN) of the pricing plan that's used to compute the Amazon Web Services charges for a
    billing group."""


class ComputationPreferenceDict(TypedDict):
    pricing_plan_arn: str
