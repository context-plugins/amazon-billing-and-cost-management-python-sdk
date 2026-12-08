from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.multiplier_type import MultiplierTypeOrStr


class InvestmentMultiplier(SdkBaseModel):
    value: str
    """The multiplier value, expressed as a decimal string to preserve precision. The value is digits with an optional
    decimal point and is 1–1000 characters. The terms of the contract define this value."""

    investment_attestation_input_unit: str = Field(alias="investmentAttestationInputUnit")
    """The unit of the attestation input that the multiplier applies to, such as workloads migrated. This value is
    1–1000 characters. The terms of the contract define this value."""

    multiplier_type: MultiplierTypeOrStr = Field(alias="multiplierType")
    """The type of the multiplier. A value of PERCENTAGE applies a percentage of a value. A value of CURRENCY_AMOUNT
    applies a currency amount per unit of attestation input. The terms of the contract define this value."""


class InvestmentMultiplierDict(TypedDict):
    value: str
    investment_attestation_input_unit: str
    multiplier_type: MultiplierTypeOrStr
