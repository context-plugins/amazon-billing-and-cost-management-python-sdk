from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetBillingTransferPreferenceRequest(SdkBaseModel):
    responsibility_transfer_arn: str = Field(alias="ResponsibilityTransferArn")
    """The Amazon Resource Name (ARN) of the billing transfer whose preference you want to retrieve."""


class GetBillingTransferPreferenceRequestDict(TypedDict):
    responsibility_transfer_arn: str
