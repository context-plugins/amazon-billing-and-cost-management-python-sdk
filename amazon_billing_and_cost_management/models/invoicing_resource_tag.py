from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class InvoicingResourceTag(SdkBaseModel):
    key: str = Field(alias="Key")
    """The object key of your of your resource tag."""

    value: str = Field(alias="Value")
    """The specific value of the resource tag."""


class InvoicingResourceTagDict(TypedDict):
    key: str
    value: str
