from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .billing_view_element import BillingViewElement, BillingViewElementDict


class GetBillingViewResponse(SdkBaseModel):
    billing_view: BillingViewElement = Field(alias="billingView")


class GetBillingViewResponseDict(TypedDict):
    billing_view: BillingViewElementDict
