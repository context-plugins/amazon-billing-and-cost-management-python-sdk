from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Usage(SdkBaseModel):
    usage_type: Optional[str] = Field(default=UNSET, alias="usageType")
    """The usage type."""

    usage_amount: Optional[float] = Field(default=UNSET, alias="usageAmount")
    """The usage amount."""

    operation: Optional[str] = UNSET
    """The operation value."""

    product_code: Optional[str] = Field(default=UNSET, alias="productCode")
    """The product code."""

    unit: Optional[str] = UNSET
    """The usage unit."""


class UsageDict(TypedDict):
    usage_type: NotRequired[str]
    usage_amount: NotRequired[float]
    operation: NotRequired[str]
    product_code: NotRequired[str]
    unit: NotRequired[str]
