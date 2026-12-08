from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetBillingViewRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view."""


class GetBillingViewRequestDict(TypedDict):
    arn: str
