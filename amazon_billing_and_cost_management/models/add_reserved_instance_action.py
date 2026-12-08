from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddReservedInstanceAction(SdkBaseModel):
    reserved_instances_offering_id: Optional[str] = Field(default=UNSET, alias="reservedInstancesOfferingId")
    """The ID of the Reserved Instance offering to add. For more information, see DescribeReservedInstancesOfferings."""

    instance_count: Optional[int] = Field(default=UNSET, alias="instanceCount")
    """The number of instances to add for this Reserved Instance offering."""


class AddReservedInstanceActionDict(TypedDict):
    reserved_instances_offering_id: NotRequired[str]
    instance_count: NotRequired[int]
