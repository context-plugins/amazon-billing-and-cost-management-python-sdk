from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VerifyProcurementPortalValidationResponse(SdkBaseModel):
    procurement_portal_preference_arn: str = Field(alias="ProcurementPortalPreferenceArn")
    """The Amazon Resource Name (ARN) of the procurement portal preference for which validation was completed."""


class VerifyProcurementPortalValidationResponseDict(TypedDict):
    procurement_portal_preference_arn: str
