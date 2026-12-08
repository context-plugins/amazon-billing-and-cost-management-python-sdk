from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateSourceViewsRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the billing view to disassociate source views from."""

    source_views: list[str] = Field(alias="sourceViews")
    """A list of ARNs of the source billing views to disassociate."""


class DisassociateSourceViewsRequestDict(TypedDict):
    arn: str
    source_views: list[str]
