from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListExecutionsRequest(SdkBaseModel):
    export_arn: str = Field(alias="ExportArn")
    """The Amazon Resource Name (ARN) for this export."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of objects that are returned for the request."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next set of results."""


class ListExecutionsRequestDict(TypedDict):
    export_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
