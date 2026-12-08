from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .authority import Authority, AuthorityDict
from .exemption_certificate import ExemptionCertificate, ExemptionCertificateDict


class PutTaxExemptionRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="accountIds")
    """The list of unique account identifiers."""

    authority: Authority
    exemption_type: str = Field(alias="exemptionType")
    """The exemption type. Use the supported tax exemption type description."""

    exemption_certificate: ExemptionCertificate = Field(alias="exemptionCertificate")


class PutTaxExemptionRequestDict(TypedDict):
    account_ids: list[str]
    authority: AuthorityDict
    exemption_type: str
    exemption_certificate: ExemptionCertificateDict
