from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.portal_name import PortalNameOrStr
from .feature_configurations import FeatureConfigurations, FeatureConfigurationsDict


class ProcurementPortal(SdkBaseModel):
    portal_identifier: str = Field(alias="PortalIdentifier")
    """The unique identifier of the procurement portal."""

    portal_name: PortalNameOrStr = Field(alias="PortalName")
    """The name of the procurement portal."""

    portal_display_name: Optional[str] = Field(default=UNSET, alias="PortalDisplayName")
    """The display name of the procurement portal."""

    default_feature_configurations: Optional[FeatureConfigurations] = Field(
        default=UNSET, alias="DefaultFeatureConfigurations"
    )


class ProcurementPortalDict(TypedDict):
    portal_identifier: str
    portal_name: PortalNameOrStr
    portal_display_name: NotRequired[str]
    default_feature_configurations: NotRequired[FeatureConfigurationsDict]
