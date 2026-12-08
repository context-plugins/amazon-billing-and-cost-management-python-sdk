from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NegateReservedInstanceAction(SdkBaseModel):
    reserved_instances_id: Optional[str] = Field(default=UNSET, alias="reservedInstancesId")
    """The ID of the Reserved Instance to remove."""


class NegateReservedInstanceActionDict(TypedDict):
    reserved_instances_id: NotRequired[str]
