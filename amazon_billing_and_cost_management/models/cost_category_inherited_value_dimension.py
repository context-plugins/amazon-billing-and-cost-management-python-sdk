from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dimension_name import DimensionNameOrStr


class CostCategoryInheritedValueDimension(SdkBaseModel):
    dimension_name: Optional[DimensionNameOrStr] = Field(default=UNSET, alias="DimensionName")
    """The name of the dimension that's used to group costs. If you specify LINKED_ACCOUNT_NAME, the cost category value
    is based on account name. If you specify TAG, the cost category value is based on the value of the specified tag
    key."""

    dimension_key: Optional[str] = Field(default=UNSET, alias="DimensionKey")
    """The key to extract cost category values."""


class CostCategoryInheritedValueDimensionDict(TypedDict):
    dimension_name: NotRequired[DimensionNameOrStr]
    dimension_key: NotRequired[str]
