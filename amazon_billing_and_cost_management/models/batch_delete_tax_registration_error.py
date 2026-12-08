from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchDeleteTaxRegistrationError(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The unique account identifier for the account whose tax registration couldn't be deleted during the
    BatchDeleteTaxRegistration operation."""

    message: str
    """The error message for an individual failure in the BatchDeleteTaxRegistration operation."""

    code: Optional[str] = UNSET
    """The error code for an individual failure in BatchDeleteTaxRegistration operation."""


class BatchDeleteTaxRegistrationErrorDict(TypedDict):
    account_id: str
    message: str
    code: NotRequired[str]
