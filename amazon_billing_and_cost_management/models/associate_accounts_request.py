from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociateAccountsRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the billing group that associates the array of account IDs."""

    account_ids: list[str] = Field(alias="AccountIds")
    """The associating array of account IDs."""


class AssociateAccountsRequestDict(TypedDict):
    arn: str
    account_ids: list[str]
