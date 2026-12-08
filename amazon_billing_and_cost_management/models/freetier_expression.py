from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .freetier_dimension_values import FreetierDimensionValues, FreetierDimensionValuesDict


class FreetierExpression(SdkBaseModel):
    or_: Optional[list[FreetierExpression]] = Field(default=UNSET, alias="Or")
    """Return results that match any of the Expressions that you specified. in the array."""

    and_: Optional[list[FreetierExpression]] = Field(default=UNSET, alias="And")
    """Return results that match all Expressions that you specified in the array."""

    not_: Optional[FreetierExpression] = Field(default=UNSET, alias="Not")
    dimensions: Optional[FreetierDimensionValues] = Field(default=UNSET, alias="Dimensions")


class FreetierExpressionDict(TypedDict):
    or_: NotRequired[list[FreetierExpressionDict]]
    and_: NotRequired[list[FreetierExpressionDict]]
    not_: NotRequired[FreetierExpressionDict]
    dimensions: NotRequired[FreetierDimensionValuesDict]
