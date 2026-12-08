from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .procurement_portal_preference import ProcurementPortalPreference, ProcurementPortalPreferenceDict


class GetProcurementPortalPreferenceResponse(SdkBaseModel):
    procurement_portal_preference: ProcurementPortalPreference = Field(alias="ProcurementPortalPreference")


class GetProcurementPortalPreferenceResponseDict(TypedDict):
    procurement_portal_preference: ProcurementPortalPreferenceDict
