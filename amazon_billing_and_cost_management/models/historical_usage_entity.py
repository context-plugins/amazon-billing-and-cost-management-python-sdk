from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bcm_pricing_calculator_expression import BcmPricingCalculatorExpression, BcmPricingCalculatorExpressionDict
from .bill_interval import BillInterval, BillIntervalDict


class HistoricalUsageEntity(SdkBaseModel):
    service_code: str = Field(alias="serviceCode")
    """The Amazon Web Services service code associated with the usage."""

    usage_type: str = Field(alias="usageType")
    """The type of usage."""

    operation: str
    """The specific operation associated with the usage."""

    location: Optional[str] = UNSET
    """The location associated with the usage."""

    usage_account_id: str = Field(alias="usageAccountId")
    """The Amazon Web Services account ID associated with the usage."""

    bill_interval: BillInterval = Field(alias="billInterval")
    filter_expression: BcmPricingCalculatorExpression = Field(alias="filterExpression")


class HistoricalUsageEntityDict(TypedDict):
    service_code: str
    usage_type: str
    operation: str
    location: NotRequired[str]
    usage_account_id: str
    bill_interval: BillIntervalDict
    filter_expression: BcmPricingCalculatorExpressionDict
