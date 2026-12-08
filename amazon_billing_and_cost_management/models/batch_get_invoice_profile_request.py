from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetInvoiceProfileRequest(SdkBaseModel):
    account_ids: list[str] = Field(alias="AccountIds")
    """Retrieves the corresponding invoice profile data for these account IDs."""


class BatchGetInvoiceProfileRequestDict(TypedDict):
    account_ids: list[str]
