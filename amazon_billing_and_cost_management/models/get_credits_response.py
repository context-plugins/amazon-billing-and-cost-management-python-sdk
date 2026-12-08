from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credit_data import CreditData, CreditDataDict


class GetCreditsResponse(SdkBaseModel):
    credits: Optional[list[CreditData]] = UNSET
    """The list of credits matching the request. Returns an empty list when no credits exist."""


class GetCreditsResponseDict(TypedDict):
    credits: NotRequired[list[CreditDataDict]]
