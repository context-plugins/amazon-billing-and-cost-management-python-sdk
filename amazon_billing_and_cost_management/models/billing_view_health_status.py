from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_code import StatusCodeOrStr
from .enums.status_reason import StatusReasonOrStr


class BillingViewHealthStatus(SdkBaseModel):
    status_code: Optional[StatusCodeOrStr] = Field(default=UNSET, alias="statusCode")
    """The current health status code of the billing view."""

    status_reasons: Optional[list[StatusReasonOrStr]] = Field(default=UNSET, alias="statusReasons")
    """A list of reasons explaining the current health status, if applicable."""


class BillingViewHealthStatusDict(TypedDict):
    status_code: NotRequired[StatusCodeOrStr]
    status_reasons: NotRequired[list[StatusReasonOrStr]]
