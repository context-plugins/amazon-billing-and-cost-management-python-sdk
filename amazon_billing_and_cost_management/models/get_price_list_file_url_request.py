from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetPriceListFileUrlRequest(SdkBaseModel):
    price_list_arn: str = Field(alias="PriceListArn")
    """The unique identifier that maps to where your Price List files are located. PriceListArn can be obtained from the
    ListPriceLists response."""

    file_format: str = Field(alias="FileFormat")
    """The format that you want to retrieve your Price List files in. The FileFormat can be obtained from the
    ListPriceLists response."""


class GetPriceListFileUrlRequestDict(TypedDict):
    price_list_arn: str
    file_format: str
