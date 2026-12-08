from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociateSourceViewsRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the billing view to associate source views with."""

    source_views: list[str] = Field(alias="sourceViews")
    """A list of ARNs of the source billing views to associate."""


class AssociateSourceViewsRequestDict(TypedDict):
    arn: str
    source_views: list[str]
