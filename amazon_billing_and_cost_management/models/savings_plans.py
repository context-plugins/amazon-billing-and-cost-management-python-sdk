from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.payment_option import PaymentOptionOrStr
from .enums.savings_plans_type import SavingsPlansTypeOrStr
from .enums.term_in_years import TermInYearsOrStr


class SavingsPlans(SdkBaseModel):
    payment_option: Optional[PaymentOptionOrStr] = Field(default=UNSET, alias="PaymentOption")
    """The payment option for the Savings Plans commitment."""

    savings_plans_type: Optional[SavingsPlansTypeOrStr] = Field(default=UNSET, alias="SavingsPlansType")
    """The Savings Plans type."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Region associated with the Savings Plans commitment."""

    instance_family: Optional[str] = Field(default=UNSET, alias="InstanceFamily")
    """The instance family of the Savings Plans commitment."""

    term_in_years: Optional[TermInYearsOrStr] = Field(default=UNSET, alias="TermInYears")
    """The term that you want the Savings Plans commitment for."""

    savings_plans_commitment: Optional[float] = Field(default=UNSET, alias="SavingsPlansCommitment")
    """The Savings Plans commitment."""

    offering_id: Optional[str] = Field(default=UNSET, alias="OfferingId")
    """The unique ID that's used to distinguish Savings Plans commitments from one another."""


class SavingsPlansDict(TypedDict):
    payment_option: NotRequired[PaymentOptionOrStr]
    savings_plans_type: NotRequired[SavingsPlansTypeOrStr]
    region: NotRequired[str]
    instance_family: NotRequired[str]
    term_in_years: NotRequired[TermInYearsOrStr]
    savings_plans_commitment: NotRequired[float]
    offering_id: NotRequired[str]
