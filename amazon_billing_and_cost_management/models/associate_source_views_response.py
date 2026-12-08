from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AssociateSourceViewsResponse(SdkBaseModel):
    arn: str
    """The ARN of the billing view that the source views were associated with."""


class AssociateSourceViewsResponseDict(TypedDict):
    arn: str
