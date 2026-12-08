from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_cny import CurrencyCnyOrStr
from .enums.payment_option_enum_all_upfront import PaymentOptionEnumAllUpfrontOrStr
from .enums.plan_type import PlanTypeOrStr


class ParentSavingsPlanOffering(SdkBaseModel):
    offering_id: Optional[str] = Field(default=UNSET, alias="offeringId")
    """The ID of the offering."""

    payment_option: Optional[PaymentOptionEnumAllUpfrontOrStr] = Field(default=UNSET, alias="paymentOption")
    """The payment option."""

    plan_type: Optional[PlanTypeOrStr] = Field(default=UNSET, alias="planType")
    """The plan type."""

    duration_seconds: Optional[int] = Field(default=UNSET, alias="durationSeconds")
    """The duration, in seconds."""

    currency: Optional[CurrencyCnyOrStr] = UNSET
    """The currency."""

    plan_description: Optional[str] = Field(default=UNSET, alias="planDescription")
    """The description."""


class ParentSavingsPlanOfferingDict(TypedDict):
    offering_id: NotRequired[str]
    payment_option: NotRequired[PaymentOptionEnumAllUpfrontOrStr]
    plan_type: NotRequired[PlanTypeOrStr]
    duration_seconds: NotRequired[int]
    currency: NotRequired[CurrencyCnyOrStr]
    plan_description: NotRequired[str]
