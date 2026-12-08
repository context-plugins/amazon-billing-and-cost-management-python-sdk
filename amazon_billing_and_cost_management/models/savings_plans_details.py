from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SavingsPlansDetails(SdkBaseModel):
    region: Optional[str] = Field(default=UNSET, alias="Region")
    """A collection of Amazon Web Services resources in a geographic area. Each Amazon Web Services Region is isolated
    and independent of the other Regions."""

    instance_family: Optional[str] = Field(default=UNSET, alias="InstanceFamily")
    """A group of instance types that Savings Plans applies to."""

    offering_id: Optional[str] = Field(default=UNSET, alias="OfferingId")
    """The unique ID that's used to distinguish Savings Plans from one another."""


class SavingsPlansDetailsDict(TypedDict):
    region: NotRequired[str]
    instance_family: NotRequired[str]
    offering_id: NotRequired[str]
