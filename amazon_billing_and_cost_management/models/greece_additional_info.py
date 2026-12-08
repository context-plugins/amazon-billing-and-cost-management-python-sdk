from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GreeceAdditionalInfo(SdkBaseModel):
    contracting_authority_code: Optional[str] = Field(default=UNSET, alias="contractingAuthorityCode")
    """The code of contracting authority for e-invoicing."""


class GreeceAdditionalInfoDict(TypedDict):
    contracting_authority_code: NotRequired[str]
