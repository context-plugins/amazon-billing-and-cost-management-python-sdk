from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .amount import Amount, AmountDict
from .attestation_quantity import AttestationQuantity, AttestationQuantityDict


class AttestationValue(SdkBaseModel):
    """Exactly one member is set."""

    attestation_amount: Optional[Amount] = Field(default=UNSET, alias="attestationAmount")
    attestation_quantities: Optional[list[AttestationQuantity]] = Field(default=UNSET, alias="attestationQuantities")
    """The value attested as one or more quantities, each with its own unit. The list contains at most 50 quantities."""


class AttestationValueDict(TypedDict):
    attestation_amount: NotRequired[AmountDict]
    attestation_quantities: NotRequired[list[AttestationQuantityDict]]
