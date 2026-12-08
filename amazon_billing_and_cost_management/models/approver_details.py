from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ApproverDetails(SdkBaseModel):
    name: str
    """The name of the approver as it appears on the contract. This value can be up to 256 characters."""

    title: str
    """The title of the approver, such as Chief Financial Officer. This value can be up to 256 characters."""

    email: str
    """The email address of the approver. This value is 3–256 characters and must be a valid email address."""


class ApproverDetailsDict(TypedDict):
    name: str
    title: str
    email: str
