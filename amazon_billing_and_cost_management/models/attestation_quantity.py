from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AttestationQuantity(SdkBaseModel):
    attestation_volume: str = Field(alias="attestationVolume")
    """The number of units being attested, expressed as a decimal string to preserve precision. The value is digits with
    an optional decimal point and is 1–1000 characters."""

    attestation_unit: str = Field(alias="attestationUnit")
    """The unit of the attestation, such as workloads migrated. This value is 1–1000 characters."""


class AttestationQuantityDict(TypedDict):
    attestation_volume: str
    attestation_unit: str
