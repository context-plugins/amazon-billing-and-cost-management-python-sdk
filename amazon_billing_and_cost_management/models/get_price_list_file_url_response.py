from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetPriceListFileUrlResponse(SdkBaseModel):
    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The URL to download your Price List file from."""


class GetPriceListFileUrlResponseDict(TypedDict):
    url: NotRequired[str]
