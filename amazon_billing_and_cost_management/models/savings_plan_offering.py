from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_cny import CurrencyCnyOrStr
from .enums.payment_option_enum_all_upfront import PaymentOptionEnumAllUpfrontOrStr
from .enums.plan_type import PlanTypeOrStr
from .enums.product_type_variant_kqplas import ProductTypeVariantKqplasOrStr
from .savings_plan_offering_property import SavingsPlanOfferingProperty, SavingsPlanOfferingPropertyDict


class SavingsPlanOffering(SdkBaseModel):
    offering_id: Optional[str] = Field(default=UNSET, alias="offeringId")
    """The ID of the offering."""

    product_types: Optional[list[ProductTypeVariantKqplasOrStr]] = Field(default=UNSET, alias="productTypes")
    """The product type."""

    plan_type: Optional[PlanTypeOrStr] = Field(default=UNSET, alias="planType")
    """The plan type."""

    description: Optional[str] = UNSET
    """The description."""

    payment_option: Optional[PaymentOptionEnumAllUpfrontOrStr] = Field(default=UNSET, alias="paymentOption")
    """The payment option."""

    duration_seconds: Optional[int] = Field(default=UNSET, alias="durationSeconds")
    """The duration, in seconds."""

    currency: Optional[CurrencyCnyOrStr] = UNSET
    """The currency."""

    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """The service."""

    usage_type: Optional[str] = Field(default=UNSET, alias="usageType")
    """The usage details of the line item in the billing report."""

    operation: Optional[str] = UNSET
    """The specific Amazon Web Services operation for the line item in the billing report."""

    properties: Optional[list[SavingsPlanOfferingProperty]] = UNSET
    """The properties."""


class SavingsPlanOfferingDict(TypedDict):
    offering_id: NotRequired[str]
    product_types: NotRequired[list[ProductTypeVariantKqplasOrStr]]
    plan_type: NotRequired[PlanTypeOrStr]
    description: NotRequired[str]
    payment_option: NotRequired[PaymentOptionEnumAllUpfrontOrStr]
    duration_seconds: NotRequired[int]
    currency: NotRequired[CurrencyCnyOrStr]
    service_code: NotRequired[str]
    usage_type: NotRequired[str]
    operation: NotRequired[str]
    properties: NotRequired[list[SavingsPlanOfferingPropertyDict]]
