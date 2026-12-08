from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .auto_transfer_billing_group_creation_preference import (
    AutoTransferBillingGroupCreationPreference,
    AutoTransferBillingGroupCreationPreferenceDict,
)


class UpdateBillingTransferPreferenceRequest(SdkBaseModel):
    responsibility_transfer_arn: str = Field(alias="ResponsibilityTransferArn")
    """The Amazon Resource Name (ARN) of the billing transfer whose preference you want to set."""

    auto_billing_transfer_billing_group_creation: AutoTransferBillingGroupCreationPreference = Field(
        alias="AutoBillingTransferBillingGroupCreation"
    )


class UpdateBillingTransferPreferenceRequestDict(TypedDict):
    responsibility_transfer_arn: str
    auto_billing_transfer_billing_group_creation: AutoTransferBillingGroupCreationPreferenceDict
