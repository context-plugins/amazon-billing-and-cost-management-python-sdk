from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.heritage_status import HeritageStatusOrStr


class GetTaxInheritanceResponse(SdkBaseModel):
    heritage_status: Optional[HeritageStatusOrStr] = Field(default=UNSET, alias="heritageStatus")
    """The tax inheritance status."""


class GetTaxInheritanceResponseDict(TypedDict):
    heritage_status: NotRequired[HeritageStatusOrStr]
