from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BillingGroupCostReportElement(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of a billing group."""

    aws_cost: Optional[str] = Field(default=UNSET, alias="AWSCost")
    """The actual Amazon Web Services charges for the billing group."""

    proforma_cost: Optional[str] = Field(default=UNSET, alias="ProformaCost")
    """The hypothetical Amazon Web Services charges based on the associated pricing plan of a billing group."""

    margin: Optional[str] = Field(default=UNSET, alias="Margin")
    """The billing group margin."""

    margin_percentage: Optional[str] = Field(default=UNSET, alias="MarginPercentage")
    """The percentage of billing group margin."""

    currency: Optional[str] = Field(default=UNSET, alias="Currency")
    """The displayed currency."""


class BillingGroupCostReportElementDict(TypedDict):
    arn: NotRequired[str]
    aws_cost: NotRequired[str]
    proforma_cost: NotRequired[str]
    margin: NotRequired[str]
    margin_percentage: NotRequired[str]
    currency: NotRequired[str]
