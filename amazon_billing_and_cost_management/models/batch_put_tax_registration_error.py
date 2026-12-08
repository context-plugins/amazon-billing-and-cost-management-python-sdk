from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchPutTaxRegistrationError(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The unique account identifier for the account that the tax registration couldn't be added, or updated during the
    BatchPutTaxRegistration operation."""

    message: str
    """The error message for an individual failure in the BatchPutTaxRegistration operation."""

    code: Optional[str] = UNSET
    """The error code for an individual failure in the BatchPutTaxRegistration operation."""


class BatchPutTaxRegistrationErrorDict(TypedDict):
    account_id: str
    message: str
    code: NotRequired[str]
