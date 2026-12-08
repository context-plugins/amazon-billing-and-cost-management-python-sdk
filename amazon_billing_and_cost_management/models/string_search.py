from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StringSearch(SdkBaseModel):
    search_option: Literal["STARTS_WITH"] = Field(default="STARTS_WITH", alias="searchOption")
    """The type of search operation to perform on the string value. Determines how the search value is matched against
    the target field."""

    search_value: str = Field(alias="searchValue")
    """The string value to use in the search operation. This value is compared against the target field using the
    specified search option."""


class StringSearchDict(TypedDict):
    search_option: Literal["STARTS_WITH"]
    search_value: str
