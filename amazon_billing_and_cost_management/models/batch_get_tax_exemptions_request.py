from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetTaxExemptionsRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="accountIds")
    """List of unique account identifiers."""


class BatchGetTaxExemptionsRequestDict(TypedDict):
    account_ids: list[str]
