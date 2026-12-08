from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_cny import CurrencyCnyOrStr
from .enums.payment_option_enum_all_upfront import PaymentOptionEnumAllUpfrontOrStr
from .enums.product_type_variant_kqplas import ProductTypeVariantKqplasOrStr
from .enums.savings_plan_type import SavingsPlanTypeOrStr
from .enums.state import StateOrStr


class SavingsPlan(SdkBaseModel):
    offering_id: Optional[str] = Field(default=UNSET, alias="offeringId")
    """The ID of the offering."""

    savings_plan_id: Optional[str] = Field(default=UNSET, alias="savingsPlanId")
    """The ID of the Savings Plan."""

    savings_plan_arn: Optional[str] = Field(default=UNSET, alias="savingsPlanArn")
    """The Amazon Resource Name (ARN) of the Savings Plan."""

    description: Optional[str] = UNSET
    """The description."""

    start: Optional[str] = UNSET
    """The start time."""

    end: Optional[str] = UNSET
    """The end time."""

    state: Optional[StateOrStr] = UNSET
    """The current state."""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region."""

    ec2_instance_family: Optional[str] = Field(default=UNSET, alias="ec2InstanceFamily")
    """The EC2 instance family."""

    savings_plan_type: Optional[SavingsPlanTypeOrStr] = Field(default=UNSET, alias="savingsPlanType")
    """The plan type."""

    payment_option: Optional[PaymentOptionEnumAllUpfrontOrStr] = Field(default=UNSET, alias="paymentOption")
    """The payment option."""

    product_types: Optional[list[ProductTypeVariantKqplasOrStr]] = Field(default=UNSET, alias="productTypes")
    """The product types."""

    currency: Optional[CurrencyCnyOrStr] = UNSET
    """The currency."""

    commitment: Optional[str] = UNSET
    """The hourly commitment amount in the specified currency."""

    upfront_payment_amount: Optional[str] = Field(default=UNSET, alias="upfrontPaymentAmount")
    """The up-front payment amount."""

    recurring_payment_amount: Optional[str] = Field(default=UNSET, alias="recurringPaymentAmount")
    """The recurring payment amount."""

    term_duration_in_seconds: Optional[int] = Field(default=UNSET, alias="termDurationInSeconds")
    """The duration of the term, in seconds."""

    tags: Optional[dict[str, str]] = UNSET
    """One or more tags."""

    returnable_until: Optional[str] = Field(default=UNSET, alias="returnableUntil")
    """The time until when a return for the Savings Plan can be requested. If the Savings Plan is not returnable, the
    field reflects the Savings Plans start time."""


class SavingsPlanDict(TypedDict):
    offering_id: NotRequired[str]
    savings_plan_id: NotRequired[str]
    savings_plan_arn: NotRequired[str]
    description: NotRequired[str]
    start: NotRequired[str]
    end: NotRequired[str]
    state: NotRequired[StateOrStr]
    region: NotRequired[str]
    ec2_instance_family: NotRequired[str]
    savings_plan_type: NotRequired[SavingsPlanTypeOrStr]
    payment_option: NotRequired[PaymentOptionEnumAllUpfrontOrStr]
    product_types: NotRequired[list[ProductTypeVariantKqplasOrStr]]
    currency: NotRequired[CurrencyCnyOrStr]
    commitment: NotRequired[str]
    upfront_payment_amount: NotRequired[str]
    recurring_payment_amount: NotRequired[str]
    term_duration_in_seconds: NotRequired[int]
    tags: NotRequired[dict[str, str]]
    returnable_until: NotRequired[str]
