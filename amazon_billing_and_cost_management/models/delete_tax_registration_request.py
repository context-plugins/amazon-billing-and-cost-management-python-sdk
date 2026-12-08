from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteTaxRegistrationRequest(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """Unique account identifier for the TRN information that needs to be deleted. If this isn't passed, the account ID
    corresponding to the credentials of the API caller will be used for this parameter."""


class DeleteTaxRegistrationRequestDict(TypedDict):
    account_id: NotRequired[str]
