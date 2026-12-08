from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutProcurementPortalPreferenceResponse(SdkBaseModel):
    procurement_portal_preference_arn: str = Field(alias="ProcurementPortalPreferenceArn")
    """The Amazon Resource Name (ARN) of the updated procurement portal preference."""


class PutProcurementPortalPreferenceResponseDict(TypedDict):
    procurement_portal_preference_arn: str
