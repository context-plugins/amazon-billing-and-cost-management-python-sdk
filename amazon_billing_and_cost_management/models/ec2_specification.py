from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.offering_class import OfferingClassOrStr


class Ec2Specification(SdkBaseModel):
    offering_class: Optional[OfferingClassOrStr] = Field(default=UNSET, alias="OfferingClass")
    """Indicates whether you want a recommendation for standard or convertible reservations."""


class Ec2SpecificationDict(TypedDict):
    offering_class: NotRequired[OfferingClassOrStr]
