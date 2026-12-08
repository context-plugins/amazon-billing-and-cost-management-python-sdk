from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tax_exemption import TaxExemption, TaxExemptionDict


class TaxExemptionDetails(SdkBaseModel):
    tax_exemptions: Optional[list[TaxExemption]] = Field(default=UNSET, alias="taxExemptions")
    """Tax exemptions."""

    heritage_obtained_details: Optional[bool] = Field(default=UNSET, alias="heritageObtainedDetails")
    """The indicator if the tax exemption is inherited from the consolidated billing family management account."""

    heritage_obtained_parent_entity: Optional[str] = Field(default=UNSET, alias="heritageObtainedParentEntity")
    """The consolidated billing family management account the tax exemption inherited from."""

    heritage_obtained_reason: Optional[str] = Field(default=UNSET, alias="heritageObtainedReason")
    """The reason of the heritage inheritance."""


class TaxExemptionDetailsDict(TypedDict):
    tax_exemptions: NotRequired[list[TaxExemptionDict]]
    heritage_obtained_details: NotRequired[bool]
    heritage_obtained_parent_entity: NotRequired[str]
    heritage_obtained_reason: NotRequired[str]
