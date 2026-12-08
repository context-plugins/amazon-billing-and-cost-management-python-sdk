from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.key_freetier_dimension_values import KeyFreetierDimensionValuesOrStr
from .enums.match_option_freetier_dimension_values import MatchOptionFreetierDimensionValuesOrStr


class FreetierDimensionValues(SdkBaseModel):
    key: KeyFreetierDimensionValuesOrStr = Field(alias="Key")
    """The name of the dimension that you want to filter on."""

    values: list[str] = Field(alias="Values")
    """The metadata values you can specify to filter upon, so that the results all match at least one of the specified
    values."""

    match_options: list[MatchOptionFreetierDimensionValuesOrStr] = Field(alias="MatchOptions")
    """The match options that you can use to filter your results. You can specify only one of these values in the
    array."""


class FreetierDimensionValuesDict(TypedDict):
    key: KeyFreetierDimensionValuesOrStr
    values: list[str]
    match_options: list[MatchOptionFreetierDimensionValuesOrStr]
