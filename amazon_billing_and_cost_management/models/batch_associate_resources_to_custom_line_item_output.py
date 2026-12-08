from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .associate_resource_response_element import AssociateResourceResponseElement, AssociateResourceResponseElementDict


class BatchAssociateResourcesToCustomLineItemOutput(SdkBaseModel):
    successfully_associated_resources: Optional[list[AssociateResourceResponseElement]] = Field(
        default=UNSET, alias="SuccessfullyAssociatedResources"
    )
    """A list of AssociateResourceResponseElement for each resource that's been associated to a percentage custom line
    item successfully."""

    failed_associated_resources: Optional[list[AssociateResourceResponseElement]] = Field(
        default=UNSET, alias="FailedAssociatedResources"
    )
    """A list of AssociateResourceResponseElement for each resource that failed association to a percentage custom line
    item."""


class BatchAssociateResourcesToCustomLineItemOutputDict(TypedDict):
    successfully_associated_resources: NotRequired[list[AssociateResourceResponseElementDict]]
    failed_associated_resources: NotRequired[list[AssociateResourceResponseElementDict]]
