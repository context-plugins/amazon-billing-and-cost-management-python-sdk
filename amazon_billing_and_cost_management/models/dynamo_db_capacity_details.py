from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DynamoDbCapacityDetails(SdkBaseModel):
    capacity_units: Optional[str] = Field(default=UNSET, alias="CapacityUnits")
    """The capacity unit of the recommended reservation."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The Amazon Web Services Region of the recommended reservation."""


class DynamoDbCapacityDetailsDict(TypedDict):
    capacity_units: NotRequired[str]
    region: NotRequired[str]
