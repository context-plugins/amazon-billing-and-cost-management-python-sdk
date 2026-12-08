from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disassociate_resource_response_element import (
    DisassociateResourceResponseElement,
    DisassociateResourceResponseElementDict,
)


class BatchDisassociateResourcesFromCustomLineItemOutput(SdkBaseModel):
    successfully_disassociated_resources: Optional[list[DisassociateResourceResponseElement]] = Field(
        default=UNSET, alias="SuccessfullyDisassociatedResources"
    )
    """A list of DisassociateResourceResponseElement for each resource that's been disassociated from a percentage
    custom line item successfully."""

    failed_disassociated_resources: Optional[list[DisassociateResourceResponseElement]] = Field(
        default=UNSET, alias="FailedDisassociatedResources"
    )
    """A list of DisassociateResourceResponseElement for each resource that failed disassociation from a percentage
    custom line item."""


class BatchDisassociateResourcesFromCustomLineItemOutputDict(TypedDict):
    successfully_disassociated_resources: NotRequired[list[DisassociateResourceResponseElementDict]]
    failed_disassociated_resources: NotRequired[list[DisassociateResourceResponseElementDict]]
