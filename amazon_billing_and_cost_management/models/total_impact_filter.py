from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.numeric_operator import NumericOperatorOrStr


class TotalImpactFilter(SdkBaseModel):
    numeric_operator: NumericOperatorOrStr = Field(alias="NumericOperator")
    """The comparing value that's used in the filter."""

    start_value: float = Field(alias="StartValue")
    """The lower bound dollar value that's used in the filter."""

    end_value: Optional[float] = Field(default=UNSET, alias="EndValue")
    """The upper bound dollar value that's used in the filter."""


class TotalImpactFilterDict(TypedDict):
    numeric_operator: NumericOperatorOrStr
    start_value: float
    end_value: NotRequired[float]
