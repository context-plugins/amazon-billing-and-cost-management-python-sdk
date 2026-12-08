from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Contact(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the contact person or role."""

    email: Optional[str] = Field(default=UNSET, alias="Email")
    """The email address of the contact person or role."""


class ContactDict(TypedDict):
    name: NotRequired[str]
    email: NotRequired[str]
