from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetProcurementPortalPreferenceRequest(SdkBaseModel):
    procurement_portal_preference_arn: str = Field(alias="ProcurementPortalPreferenceArn")
    """The Amazon Resource Name (ARN) of the procurement portal preference to retrieve."""


class GetProcurementPortalPreferenceRequestDict(TypedDict):
    procurement_portal_preference_arn: str
