from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute import Attribute, AttributeDict


class BillingGroupCostReportResultElement(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Number (ARN) that uniquely identifies the billing group."""

    aws_cost: Optional[str] = Field(default=UNSET, alias="AWSCost")
    """The actual Amazon Web Services charges for the billing group."""

    proforma_cost: Optional[str] = Field(default=UNSET, alias="ProformaCost")
    """The hypothetical Amazon Web Services charges based on the associated pricing plan of a billing group."""

    margin: Optional[str] = Field(default=UNSET, alias="Margin")
    """The billing group margin."""

    margin_percentage: Optional[str] = Field(default=UNSET, alias="MarginPercentage")
    """The percentage of the billing group margin."""

    currency: Optional[str] = Field(default=UNSET, alias="Currency")
    """The displayed currency."""

    attributes: Optional[list[Attribute]] = Field(default=UNSET, alias="Attributes")
    """The list of key-value pairs that represent the attributes by which the BillingGroupCostReportResults are grouped.
    For example, if you want the Amazon S3 service-level breakdown of a billing group for November 2023, the attributes
    list will contain a key-value pair of "PRODUCT_NAME" and "S3" and a key-value pair of "BILLING_PERIOD" and "Nov
    2023"."""


class BillingGroupCostReportResultElementDict(TypedDict):
    arn: NotRequired[str]
    aws_cost: NotRequired[str]
    proforma_cost: NotRequired[str]
    margin: NotRequired[str]
    margin_percentage: NotRequired[str]
    currency: NotRequired[str]
    attributes: NotRequired[list[AttributeDict]]
