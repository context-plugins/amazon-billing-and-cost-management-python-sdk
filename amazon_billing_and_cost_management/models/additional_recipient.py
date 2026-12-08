from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AdditionalRecipient(SdkBaseModel):
    email: str
    """The email address of the recipient. This value is 3–256 characters and must be a valid email address."""


class AdditionalRecipientDict(TypedDict):
    email: str
