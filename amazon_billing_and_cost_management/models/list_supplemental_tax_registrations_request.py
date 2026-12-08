from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListSupplementalTaxRegistrationsRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The number of taxRegistrations results you want in one response."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results."""


class ListSupplementalTaxRegistrationsRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
