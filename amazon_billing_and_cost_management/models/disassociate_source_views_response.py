from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateSourceViewsResponse(SdkBaseModel):
    arn: str
    """The ARN of the billing view that the source views were disassociated from."""


class DisassociateSourceViewsResponseDict(TypedDict):
    arn: str
