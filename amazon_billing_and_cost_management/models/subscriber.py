from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr
from .enums.type import TypeOrStr


class Subscriber(SdkBaseModel):
    address: Optional[str] = Field(default=UNSET, alias="Address")
    """The email address or SNS Amazon Resource Name (ARN). This depends on the Type."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The notification delivery channel."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """Indicates if the subscriber accepts the notifications."""


class SubscriberDict(TypedDict):
    address: NotRequired[str]
    type_: NotRequired[TypeOrStr]
    status: NotRequired[StatusOrStr]
