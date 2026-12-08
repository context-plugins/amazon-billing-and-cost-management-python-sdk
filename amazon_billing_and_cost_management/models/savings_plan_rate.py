from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_cny import CurrencyCnyOrStr
from .enums.product_type import ProductTypeOrStr
from .enums.service_code import ServiceCodeOrStr
from .enums.unit import UnitOrStr
from .savings_plan_rate_property import SavingsPlanRateProperty, SavingsPlanRatePropertyDict


class SavingsPlanRate(SdkBaseModel):
    rate: Optional[str] = UNSET
    """The rate."""

    currency: Optional[CurrencyCnyOrStr] = UNSET
    """The currency."""

    unit: Optional[UnitOrStr] = UNSET
    """The unit."""

    product_type: Optional[ProductTypeOrStr] = Field(default=UNSET, alias="productType")
    """The product type."""

    service_code: Optional[ServiceCodeOrStr] = Field(default=UNSET, alias="serviceCode")
    """The service."""

    usage_type: Optional[str] = Field(default=UNSET, alias="usageType")
    """The usage details of the line item in the billing report."""

    operation: Optional[str] = UNSET
    """The specific Amazon Web Services operation for the line item in the billing report."""

    properties: Optional[list[SavingsPlanRateProperty]] = UNSET
    """The properties."""


class SavingsPlanRateDict(TypedDict):
    rate: NotRequired[str]
    currency: NotRequired[CurrencyCnyOrStr]
    unit: NotRequired[UnitOrStr]
    product_type: NotRequired[ProductTypeOrStr]
    service_code: NotRequired[ServiceCodeOrStr]
    usage_type: NotRequired[str]
    operation: NotRequired[str]
    properties: NotRequired[list[SavingsPlanRatePropertyDict]]
