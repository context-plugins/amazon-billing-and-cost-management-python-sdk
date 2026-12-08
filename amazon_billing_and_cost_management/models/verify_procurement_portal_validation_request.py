from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifyProcurementPortalValidationRequest(SdkBaseModel):
    procurement_portal_preference_arn: str = Field(alias="ProcurementPortalPreferenceArn")
    """The Amazon Resource Name (ARN) of the procurement portal preference to validate."""

    code: str = Field(alias="Code")
    """The validation code received from the procurement portal in response to a previous
    SendProcurementPortalValidation request."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure idempotency of the request."""


class VerifyProcurementPortalValidationRequestDict(TypedDict):
    procurement_portal_preference_arn: str
    code: str
    client_token: NotRequired[str]
