from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amount import Amount, AmountDict
from .interval import Interval, IntervalDict
from .investment_multiplier import InvestmentMultiplier, InvestmentMultiplierDict
from .investment_restriction import InvestmentRestriction, InvestmentRestrictionDict


class OutcomeBasedInvestment(SdkBaseModel):
    investment_id: str = Field(alias="investmentId")
    """The identifier of the investment, as returned by ListContractualInvestments. This value is 1–36 characters."""

    outcome_description: str = Field(alias="outcomeDescription")
    """The description of what must be completed to attest the outcome. This value is 1–2048 characters."""

    attestation_window: Interval = Field(alias="attestationWindow")
    investment_restrictions: Optional[list[InvestmentRestriction]] = Field(
        default=UNSET, alias="investmentRestrictions"
    )
    """The restrictions that cap the value that can be disbursed for the investment. The list contains at most 10
    restrictions."""

    investment_multipliers: Optional[list[InvestmentMultiplier]] = Field(default=UNSET, alias="investmentMultipliers")
    """The multipliers used to compute the investment value from the attestation input. The list contains at most 200
    multipliers. Multipliers are derived from the terms of the private pricing contract."""

    disbursed_value: Amount = Field(alias="disbursedValue")


class OutcomeBasedInvestmentDict(TypedDict):
    investment_id: str
    outcome_description: str
    attestation_window: IntervalDict
    investment_restrictions: NotRequired[list[InvestmentRestrictionDict]]
    investment_multipliers: NotRequired[list[InvestmentMultiplierDict]]
    disbursed_value: AmountDict
