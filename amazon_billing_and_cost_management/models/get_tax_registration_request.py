from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetTaxRegistrationRequest(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """Your unique account identifier."""


class GetTaxRegistrationRequestDict(TypedDict):
    account_id: NotRequired[str]
