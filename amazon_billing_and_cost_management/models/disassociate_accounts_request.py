from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateAccountsRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the billing group that the array of account IDs will disassociate from."""

    account_ids: list[str] = Field(alias="AccountIds")
    """The array of account IDs to disassociate."""


class DisassociateAccountsRequestDict(TypedDict):
    arn: str
    account_ids: list[str]
