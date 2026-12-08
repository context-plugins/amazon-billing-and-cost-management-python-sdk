from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BelgiumAdditionalInfo(SdkBaseModel):
    peppol_id: Optional[str] = Field(default=UNSET, alias="peppolId")
    """The Peppol ID for electronic invoicing in Belgium."""

    is_mercurius_box_enabled: Optional[bool] = Field(default=UNSET, alias="isMercuriusBoxEnabled")
    """Indicates whether the Mercurius e-invoicing box is enabled for business-to-government (B2G) invoicing in
    Belgium."""


class BelgiumAdditionalInfoDict(TypedDict):
    peppol_id: NotRequired[str]
    is_mercurius_box_enabled: NotRequired[bool]
