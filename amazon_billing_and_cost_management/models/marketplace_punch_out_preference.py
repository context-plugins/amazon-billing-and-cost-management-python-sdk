from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MarketplacePunchOutPreference(SdkBaseModel):
    approval_request_redirect_url: Optional[str] = Field(default=UNSET, alias="ApprovalRequestRedirectUrl")
    """The URL that buyers are redirected to for approval requests in the procurement portal. This is only supported for
    Coupa. When provided together with the procurement portal instance endpoint, its host must match the host of that
    endpoint."""


class MarketplacePunchOutPreferenceDict(TypedDict):
    approval_request_redirect_url: NotRequired[str]
