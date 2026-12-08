from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteCustomLineItemOutput(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the deleted custom line item."""


class DeleteCustomLineItemOutputDict(TypedDict):
    arn: NotRequired[str]
