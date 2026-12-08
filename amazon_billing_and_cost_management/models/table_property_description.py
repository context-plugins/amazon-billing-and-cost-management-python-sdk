from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TablePropertyDescription(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the table."""

    valid_values: Optional[list[str]] = Field(default=UNSET, alias="ValidValues")
    """The valid values for the table."""

    default_value: Optional[str] = Field(default=UNSET, alias="DefaultValue")
    """The default value for the table."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the table."""


class TablePropertyDescriptionDict(TypedDict):
    name: NotRequired[str]
    valid_values: NotRequired[list[str]]
    default_value: NotRequired[str]
    description: NotRequired[str]
