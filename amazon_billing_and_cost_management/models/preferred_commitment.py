from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.payment_option_preferred_commitment import PaymentOptionPreferredCommitmentOrStr
from .enums.term import TermOrStr


class PreferredCommitment(SdkBaseModel):
    term: Optional[TermOrStr] = UNSET
    """The preferred length of the commitment period. If the value is null, it will default to ThreeYears (highest
    savings) where applicable."""

    payment_option: Optional[PaymentOptionPreferredCommitmentOrStr] = Field(default=UNSET, alias="paymentOption")
    """The preferred upfront payment structure for commitments. If the value is null, it will default to AllUpfront
    (highest savings) where applicable."""


class PreferredCommitmentDict(TypedDict):
    term: NotRequired[TermOrStr]
    payment_option: NotRequired[PaymentOptionPreferredCommitmentOrStr]
