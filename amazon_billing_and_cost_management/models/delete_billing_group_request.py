from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteBillingGroupRequest(SdkBaseModel):
    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) of the billing group that you're deleting."""


class DeleteBillingGroupRequestDict(TypedDict):
    arn: str
