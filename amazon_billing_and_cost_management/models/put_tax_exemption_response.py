from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutTaxExemptionResponse(SdkBaseModel):
    case_id: Optional[str] = Field(default=UNSET, alias="caseId")
    """The customer support case ID."""


class PutTaxExemptionResponseDict(TypedDict):
    case_id: NotRequired[str]
