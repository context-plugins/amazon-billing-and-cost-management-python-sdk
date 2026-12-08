from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .associate_resource_error import AssociateResourceError, AssociateResourceErrorDict


class DisassociateResourceResponseElement(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The resource ARN that was disassociated from the custom line item."""

    error: Optional[AssociateResourceError] = Field(default=UNSET, alias="Error")


class DisassociateResourceResponseElementDict(TypedDict):
    arn: NotRequired[str]
    error: NotRequired[AssociateResourceErrorDict]
